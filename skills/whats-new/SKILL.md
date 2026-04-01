---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New — Tech Research Agent

**Goal**: Get user inputs once, research all relevant resources/RSS efficiently, output JSON+HTML, and open the HTML in the default browser.

## Agent Execution Contract

Follow this exact order:
1. Ask for missing inputs once.
2. Run the full research sweep for all selected domains (resources + RSS).
3. Build JSON and HTML.
4. Open HTML in default browser.
5. Report final file paths + `opened: true/false`.

Do not stop after JSON creation. Task is complete only after browser open is attempted.
Do not assume a source was checked; record explicit evidence in `sourcesChecked`.

## Quick Input (ask once)

Ask only once (skip any item already provided):
1. **Domains** (default: all): A=AI, B=DevTools, C=Web/JS, D=Security, E=Repos
2. **Window**: 24h / 7d / 14d / 30d
3. **Depth**: `brief` / `deep` / `comprehensive` (default: `deep`)

## Core Rules

1. **Efficiency first**: collect inputs once, then run one sweep per domain, in parallel when possible.
2. **Source priority**: official sources and project feeds first; use secondary sources only for validation.
3. **RSS is mandatory when relevant**: if a source provides RSS/Atom, include it in collection.
4. **Strict filtering**:
   - Keep: major release, breaking change, deprecation, security advisory, major pricing/platform shift, major repo momentum.
   - Window is strict by chosen time range.
   - Deduplicate cross-domain items.
5. **Full-content summarization is required**:
   - RSS title/description is discovery only, not final evidence.
   - For every kept item, open the canonical `link` and read the full article/page body before writing `summary`.
   - If the source is a newsletter/archive page (for example `news.smol.ai/issues/...`), summarize the full page content, not only the headline/dek.
   - If full-page fetch fails, mark source in `sourcesChecked` with status + notes and do not pretend a full summary was produced.
6. **Evidence**: include as many strong references as available (typically 2-12), with at least 1 official/primary reference.
   - Prefer 4-8+ references on major/high-impact items when available.
   - Every output item must include at least 1 reference.
7. **Reason is mandatory**:
   - Every output item must include `whyInteresting` (explicitly: why it is important).
8. **Output is mandatory**: always generate JSON + HTML and open HTML in default browser.
9. **Completion criteria**:
   - valid normalized JSON exists
   - HTML exists
   - build command executed with `--require-full-content`
   - browser open command executed (`--open` preferred)
   - return paths to JSON + HTML
   - `sourcesChecked` includes every attempted source with status + notes when needed

## Coverage Gates (no silent skipping)

1. Use `references/sources.md` as baseline catalog, not suggestion.
2. For each selected domain, check:
   - domain Websites list
   - domain RSS list
   - domain Repos/Validation list
3. Also run Cross-Domain discovery sources for global signal collection.
4. If a source is unreachable/auth-walled/timeout:
   - do not drop it silently
   - add entry in `sourcesChecked` with status (`auth-wall`, `timeout`, `error`, `skipped`) and reason in `notes`
5. If RSS fails, fallback to website/release/changelog source for that same provider and keep both records.
6. In `comprehensive` mode: cover all listed resources for selected domains before finishing.

## Workflow

### 1) Lock Scope

Use defaults if missing: domains=all, window=7d, depth=deep.

### 2) Research Sweep (efficient)

For each selected domain:
1. Collect from primary official sources.
2. Collect relevant RSS/Atom feeds (official/project/newsletter feeds).
3. Expand candidates by opening their canonical pages and extracting full body content.
4. Write summaries only from full page content (never only from RSS snippet text).
5. Validate important claims with secondary/validation sources.
6. For blocked/unreachable sources, keep explicit `sourcesChecked` entries (`found: 0` + status + notes).
7. Do not finish domain sweep until websites + RSS + validation repos are all attempted.
8. You may use subagents to fetch resources in parallel for simplicity and faster coverage, as long as evidence is merged into one final `sourcesChecked` list.

Run RSS health check before finalizing report:

```bash
node skills/whats-new/scripts/check-rss.mjs \
  --sources skills/whats-new/references/sources.md \
  --json-out ~/tmp/{ts}-whats-new-rss-check.json
```

### 3) Filter + Rank

- Keep only high-signal items.
- Dedup and rank by: recency + authority + relevance + shipped-code/security impact.
- Show as many quality items as possible (do not discard good items to match rigid quotas).
- Summary quality gate: each kept item summary must reflect key points from the full article body (main claim, concrete updates, and why it matters).
- Suggested floor:
  - `brief`: 8+ items
  - `deep`: 15+ items
  - `comprehensive`: 25+ items (if signal supports it)
- Each section should include all qualified items for that domain.

### 4) Build Required Output

1. Build JSON using `scripts/report-schema.mjs`.
2. Save raw JSON in temp folder.
3. Generate HTML report.
4. **Always open HTML in default browser.**
5. Return created file paths and open status.

Use this command (recommended):

```bash
node skills/whats-new/scripts/build-report.mjs \
  --input ~/tmp/{ts}-whats-new.raw.json \
  --json-out ~/tmp/{ts}-whats-new.json \
  --output ~/tmp/{ts}-whats-new.html \
  --require-full-content \
  --open
```

Install deps if needed: `npm install --prefix skills/whats-new`

Fallback (if script unavailable):
1. Copy `scripts/report-template.html` to temp.
2. Replace `__REPORT_DATA__` with JSON.
3. Open result in default browser (`open` / `xdg-open` / `start`).

## Tools

Prefer Octocode MCP + local scripts:
- `githubSearchRepositories`
- `githubViewRepoStructure`
- `githubGetFileContent`
- `githubSearchCode`
- `githubSearchPullRequests` (optional validation)
- `WebFetch` (RSS pages and non-auth web sources)
- Subagents for parallel resource fetching/synthesis when it reduces complexity
- `node skills/whats-new/scripts/check-rss.mjs` (RSS verification gate)

Do not use random web pages for GitHub data when Octocode GitHub tools can provide the same information.

## Build Reference (keep)

**Schema**: [scripts/report-schema.mjs](scripts/report-schema.mjs) (Zod validation)  
**Builder**: [scripts/build-report.mjs](scripts/build-report.mjs) (validates, copies template, replaces placeholder, opens browser — macOS/Windows/Linux)  
**Template**: [scripts/report-template.html](scripts/report-template.html) (self-contained SPA, placeholder: `__REPORT_DATA__`)  
**Sources Catalog**: [references/sources.md](references/sources.md) (full websites + RSS + validation catalog)  
**Data Contract Doc**: [references/dataStructure.md](references/dataStructure.md) (report object reference)

## Minimal Item Shape

```json
{"source":"","title":"","date":"","dateISO":"2026-03-30","link":"","domain":"ai|devtools|web|security|repos","type":"release|advisory|blog|changelog|newsletter|repo","tag":"FR","layer":1,"whyInteresting":"","references":[{"label":"","url":""}],"contentEvidence":{"method":"full-page","chars":1200,"fetchedAt":"2026-04-01T11:20:00Z"}}
```
