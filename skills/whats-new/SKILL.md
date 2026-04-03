---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New — Tech Research Agent

**Goal**: Lock scope, sweep RSS + cataloged sources in parallel, research gaps, assemble a validated JSON report and an HTML report, then open the HTML in the default browser.

## Quick Input

Use defaults silently when the user did not provide a value. Only ask if the request is genuinely ambiguous.

1. **Domains**: A=AI, B=DevTools, C=Web/JS, D=Security, E=Repos. Default: all
2. **Window**: `24h` / `7d` / `14d` / `30d`. Default: `7d`
3. **Depth**: `brief` / `deep` / `comprehensive`. Default: `deep`

## Non-Negotiables

1. Run all three discovery scripts before manual browsing.
2. Treat `references/sources.md` as the baseline catalog, not a suggestion.
3. Use official/product/project sources first; secondary sources validate or widen coverage.
4. Read the full canonical page before writing a kept item summary. RSS snippets are discovery-only.
5. When a source is a daily digest hub, open the dated daily post for the reporting window rather than summarizing the landing page.
6. Every kept item must include:
   - `summary` based on full-page content (120+ chars)
   - `whyImportant` (or legacy `whyInteresting`) explaining why the story matters now
   - `references` (at least one)
   - `contentEvidence.method = "full-page"` with `chars >= 200`
7. `topItems` are the hero stories — must not be duplicated inside `sections[].items`.
8. Record every checked, blocked, stale, or skipped source in `sourcesChecked` with `status`, `found`, and `notes`. Never silently drop a failed source.
9. Keep original item fields in JSON; add concise display fields (`shortTitle`, `shortDescription`) rather than replacing `title` or `summary`.
10. Low-heat stories still need useful editorial framing via `shortTitle` and `shortDescription`.
11. Deduplicate across RSS, manual browsing, and GitHub — same story from multiple sources counts once. Keep the richest version.
12. Finish only when JSON exists, HTML exists, and browser open was attempted.

## Workflow

### 1) Lock Scope

Generate `{ts}` once as `YYYYMMDD-HHmmss` (e.g. `20260404-143000`) and reuse it for every output file path. Use defaults when missing: `domains=all`, `window=7d`, `depth=deep`.

If dependencies are missing: `yarn --cwd skills/whats-new install`

### 2) Discovery (parallel)

Run all three scripts in parallel — they are independent and all read `references/sources.md`:

**RSS fetch** — candidate pool and volume by domain:

```bash
yarn --cwd skills/whats-new fetch-rss \
  --window {window} \
  --json-out ~/tmp/{ts}-whats-new-rss.json
```

**Source catalog** — full coverage checklist (websites, RSS, repos, custom resources per domain):

```bash
yarn --cwd skills/whats-new catalog-sources \
  --json-out ~/tmp/{ts}-whats-new-catalog.json
```

**RSS health check** — flags broken, stale, or empty feeds so you skip them during research:

```bash
yarn --cwd skills/whats-new check-rss \
  --window-label {window} \
  --json-out ~/tmp/{ts}-whats-new-rss-check.json
```

After all three finish, you have:

- `rss.json` → `summary` shows volume by domain, `items` gives the candidate pool for top stories
- `catalog.json` → every website, RSS feed, repo, and custom resource to track in `sourcesChecked`
- `rss-check.json` → which feeds are broken/stale/empty — do not rely on those during research

### 3) Research

Work through selected domains in priority order (highest-volume or highest-signal domains first):

1. **Triage RSS candidates** — scan the RSS candidate pool from step 2. Mark clear top stories for full-page reads.
2. **Check non-RSS sources** — visit cataloged websites that don't expose RSS. Skip feeds flagged broken/stale by the health check.
3. **Validate repo/release claims** — use Octocode GitHub tools for release notes, merged PRs, changelogs.
4. **Log everything** — record checked, blocked, and skipped sources. These become `sourcesChecked` entries.

Prefer Octocode for GitHub data, local scripts for catalog/RSS work, and direct web fetching for non-GitHub sources.

**Stopping condition**: stop when the depth floor is met (brief: 15+, deep: 30+, comprehensive: 50+) AND every cataloged source for the selected domains has been checked or logged.

When changing the local tooling:

- Edit TypeScript in `src/`
- Regenerate runnable artifacts with `yarn --cwd skills/whats-new build:scripts`
- Treat `scripts/` as built output, not the authoring source

### 4) Filter + Rank

Rank by recency, authority, shipped impact, and usefulness to a senior engineer.

Keep broadly useful signal:

- launches and releases
- product changes and deprecations
- advisories and incidents
- notable posts and research
- repo momentum and release notes
- infrastructure, pricing, and platform shifts

Quality gates:

- `tldr`: 2-5 sentences, 120+ chars, editorial not fragmentary
- item `summary`: usually 2-4 sentences, 120+ chars
- item `whyImportant`: 1-2 sentences that explain why the story matters now
- low-heat items carry concise display copy via `shortTitle` and `shortDescription`
- hero `topItems` must not be duplicated inside sections
- preserve richer upstream fields in JSON even if the reader UI uses shorter display text

### 5) Assemble Raw JSON

Write the report object to `~/tmp/{ts}-whats-new.raw.json`. Follow the schema in `references/dataStructure.md` (example + constraints) and the Zod source of truth in `src/report-schema.ts`.

Required top-level fields:

- `window` — human-readable date range (e.g. `"Mar 28-Apr 3, 2026"`)
- `windowLabel` — one of `24h`, `7d`, `14d`, `30d`
- `generated` — `YYYY-MM-DD`
- `tldr` — executive summary (120+ chars)
- `topItems` — 3-30 hero stories
- `sections` — one per domain: `ai`, `devtools`, `web`, `security`, `repos` (required); `cross` (optional, only when a story spans multiple domains)
- `sourcesChecked` — audit trail from step 3

Set `quiet: true` + `quietMsg` on any domain section with no notable items.

### 6) Build, Validate, and Open

```bash
yarn --cwd skills/whats-new build-report \
  --input ~/tmp/{ts}-whats-new.raw.json \
  --json-out ~/tmp/{ts}-whats-new.json \
  --output ~/tmp/{ts}-whats-new.html \
  --require-full-content \
  --open
```

**If validation fails**: the error output lists every failing item and the reason (missing `whyImportant`, short `summary`, missing `references`, bad `contentEvidence`). Fix the failing items in the raw JSON and re-run. Do not skip `--require-full-content`.

Fallback only if the script itself is broken:

1. Copy `scripts/report-template.html`
2. Replace `__REPORT_DATA__` with the validated JSON string
3. Open the HTML manually

## Reference Files

| File | Purpose | Used in |
|------|---------|---------|
| `references/sources.md` | Source catalog — baseline for all research | Steps 2, 3 |
| `references/dataStructure.md` | Schema guide + example JSON + constraints | Step 5 |
| `src/report-schema.ts` | Zod schema — source of truth | Step 5 |
| `src/` | Editable TypeScript + HTML source | Step 3 (tooling changes) |
| `scripts/` | Bundled/minified runnable artifacts | Steps 2, 6 |
| `scripts/report-template.html` | Self-contained UI template | Step 6 (fallback) |
