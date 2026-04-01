---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New

## Prerequisites

Verify the Octocode MCP server is configured in the project's `mcp.json` (or `.cursor/mcp.json`):

```json
"octocode-mcp": {
  "command": "npx",
  "type": "stdio",
  "args": [
    "octocode-mcp@latest"
  ]
}
```

If the server is missing, add it before proceeding — `githubSearchRepositories` and other Octocode tools are required for validation and trending discovery.

## Domains

- **A** — AI / model releases
- **B** — Developer tools / infrastructure
- **C** — Web platform / JS / browsers (framework-specific only on demand)
- **D** — Security / incidents
- **E** — GitHub repos / releases / changelogs

Default: all five.

## First Question

Ask (skip if already answered):
1. Domains? (A / B / C / D / E)
2. Window? (24h / 7d / 14d / 30d)
3. Depth? (`brief` / `deep` / `comprehensive`)

Output is always `json + html`.
Default depth: `comprehensive`.
If the user says "all", "check all resources", or equivalent, treat that as `comprehensive` and sweep the full relevant catalog.

## Output Modes

- `brief` — Use Quick-Start defaults plus the strongest 1-2 corroborating sources per chosen domain. Fast sweep, high signal only. Output a validated JSON file plus assembled HTML.
- `deep` — Walk all `Primary` and `Secondary` sources for chosen domains, then validate major claims with repo/release evidence. Output a validated JSON file plus assembled HTML.
- `comprehensive` — Search the full source catalog for chosen domains in relevance order. Check every listed `Primary`, `Secondary`, and relevant `Validation` source in `sources.md`, then `Optional` sources for net-new signal and to confirm quiet domains. Output a validated JSON file plus assembled HTML.

## Source Relevance Order

| Layer | Type | Role |
|-------|------|------|
| 0 | User-provided OPML/RSS / explicit source overrides | Ground truth |
| 1 | Domain primary sources | Highest authority |
| 2 | Domain secondary sources | Corroboration and coverage |
| 3 | Validation sources (GitHub releases, advisories, merged PRs, repo structure) | Shipped-code proof |
| 4 | Optional / discovery-only aggregators | Discovery only, never final proof alone |

Always search sources by relevance, not by convenience. Full catalog → [sources.md](sources.md).

## Rules

- Official sources first, commentary second.
- Search the most relevant sources first for the chosen domains and window.
- Cross-check major claims in 2+ sources whenever possible.
- Never act on social or aggregator signal alone — verify via Layer 1/2/3.
- JSON-first: always produce a Zod-validated JSON artifact first, then assemble the HTML from that saved JSON and open it immediately in the default browser.
- References are mandatory: every kept item must show 2-4 explicit references when available, with at least one primary or validation reference for major claims.
- **Version delta**: Major/minor only. Patch only if `[SEC]`.
- **Repo velocity**: >500 stars in window OR major/minor release OR unusually strong commit/release activity with shipped code.
- **Time window**: Restrict every query to the chosen window. Security: extract affected + fixed versions. GitHub: filter by release/push/merge date.
- **Dedup**: Cross-domain items listed once under primary impact.
- **Comprehensive means comprehensive**: if the user asks for `comprehensive`, do not stop at defaults. Sweep the full relevant catalog and record all checked sources.
- Prefer major new and interesting new: promote surprising launches, meaningful platform shifts, unusually strong repo momentum, and changes likely to alter how builders work in practice.
- Treat framework-specific sources such as React, Next.js, Vue, Svelte, and Angular as optional unless the user explicitly asks for them or discovery makes them directly relevant.

### Keep If Any True

Major release/model · deprecation/migration · pricing/quota change · security advisory · breaking API change · important perf/DX gain · unusual repo momentum with shipped code.

Also keep unusually interesting but credible items when they are clearly new, have strong evidence, and matter beyond a niche edge case.

### Discard

Listicles · generic Medium/SEO · unverified social threads · vendor marketing without shipped code · aggregator-of-aggregator.

### Impact Tags (exactly one per item)

`[BREAKING]` requires migration · `[FR]` new feature · `[SEC]` security fix/advisory.

### Security

Separate confirmed from speculation. Include affected + fixed versions. Check the actual advisory, patched release notes, or incident postmortem before reporting.

## Workflow

### Source sweep strategy

- `brief` → Quick-Start Defaults in `sources.md`, then only the strongest corroboration needed to verify top items.
- `deep` → All `Primary` + `Secondary` sources in the chosen domains, then matching `Validation` sources.
- `comprehensive` → Full ordered sweep from `sources.md`: `Primary` → `Secondary` → `Validation` → `Optional`.

### Relevance-first execution

1. **Resolve scope** — Lock domains, window, and output mode. Output artifacts are always JSON + HTML. Apply user overrides first.
2. **Discovery scan** — Check top-tier tech news, GitHub Trending, and the cross-domain discovery sources to surface candidate topics. If `daily.dev` or another aggregator is unreachable, skip and log it.
3. **Primary sweep** — Search the chosen domains' `Primary` sources in relevance order. Prefer release notes, changelogs, advisories, and vendor blogs over commentary.
4. **Secondary corroboration** — Use `Secondary` sources to confirm importance, fill gaps, or catch items missed by vendors.
5. **Validation sweep** — Use GitHub releases, repo structure, release notes, merged PRs, and advisories to prove shipped code, migrations, or fixes.
6. **Comprehensive fill** — Only in `comprehensive` mode, continue through all remaining relevant sources from `sources.md` even if you already have enough strong items.
7. **Filter** — Apply all keep/discard rules. Deduplicate across domains.
8. **Rank** — Score by recency, authority, direct relevance, shipped-code evidence, impact tag, and interestingness. Top 5-15 survive.
9. **Write** — For each surviving item include tag, source, link, date, why it matters, and explicit references.
10. **Validate + build** — Save the draft report JSON, validate it with the Zod schema, copy the HTML template, replace `__REPORT_DATA__` with the saved JSON payload, and open the final HTML.

If a source is unreachable (auth wall, timeout, 4xx/5xx), skip it, note it in `sourcesChecked` with `found: 0`, and move on.

## Tools

Map each research step to the right tool:

| Step | Tool | Notes |
|------|------|-------|
| Fetch web pages (blogs, changelogs, top-tier tech news, HN) | `WebFetch` | Returns markdown. May fail on auth-gated sites — skip and note. |
| Search GitHub repos | `githubSearchRepositories` (Octocode) | Filter by stars, pushed date, topic. |
| Read GitHub files (CHANGELOG, releases) | `githubGetFileContent` (Octocode) | Verify shipped code vs marketing. |
| Search code across repos | `githubSearchCode` (Octocode) | Find specific API changes, deprecations, migration clues. |
| Check repo structure | `githubViewRepoStructure` (Octocode) | Look for `CHANGELOG.md`, `releases/`, `docs/changelog/`. |
| Discover trending repos by topic | `githubSearchRepositories` (Octocode) | Use topic + date + star filters to detect momentum. See query patterns below. |
| Parallel domain research | `Subagent` | Launch one subagent per domain for deep/comprehensive runs. Each subagent uses `WebFetch` + Octocode. |
| Validate JSON + assemble HTML | `node scripts/build-report.mjs` | Canonical path: validate with Zod, write JSON, copy template, replace placeholder, open HTML. |

### GitHub Trending Discovery

GitHub has no official trending API. Use `githubSearchRepositories` with structured queries as a trending proxy, complemented by `WebFetch` on `github.com/trending`.

#### Query patterns

| Signal | Parameters | Detects |
|--------|-----------|---------|
| Star explosion | `created: ">=YYYY-MM-DD"` + `stars: ">500"` + `sort: "stars"` | New repos gaining stars fast |
| Topic momentum | `topicsToSearch: ["ai","llm"]` + `created: ">=YYYY-MM-DD"` + `stars: ">100"` + `sort: "stars"` | Domain-specific trending repos |
| Active popular repos | `stars: ">1000"` + `sort: "updated"` | Established repos with fresh activity |
| Fresh domain releases | `topicsToSearch: [domain]` + `sort: "updated"` + `stars: ">500"` | Recently released popular tools |

Set the `created` / date filters to match the chosen time window (e.g. `>=2026-03-25` for a 7d window from today). Adjust `stars` threshold down for narrower topics.

#### Execution order for Domain E (Repos)

1. **Scrape trending page** — `WebFetch` → `https://github.com/trending` and `https://github.com/trending?since=weekly`. Extract repo names from the returned markdown.
2. **Enrich each trending repo** — For every repo found on the trending page, call Octocode to build a short explanation:
   - `githubViewRepoStructure` → understand project layout and primary language.
   - `githubGetFileContent(path="README.md", matchString="…")` → read the first section of the README for a description of what it does and why it matters.
   - `githubSearchCode` (optional) → spot notable patterns (e.g. `breaking`, `deprecat`, `migration`) if the repo looks like a framework or library release.
   - Produce a 1-2 sentence summary per repo: what it is, why it's trending, and who should care.
3. **Topic-based discovery** — `githubSearchRepositories` → Run 2-3 queries using the patterns above (AI tooling, TS/JS tooling, infra, security tools, etc.) to catch momentum that the trending page misses.
4. **Validate top candidates** — `githubGetFileContent` → Read `CHANGELOG.md` or release notes for the strongest candidates to confirm shipped code.
5. **Merge and deduplicate** — Combine trending-page repos with topic-discovery repos. Prefer the richer explanation from step 2 when both sources surface the same repo.

## Ranking

`recency + authority + relevance + shipped_code + interestingness + tag_bonus`, descending.

| Factor | + |
|--------|---|
| Today / this week / this month | 3 / 2 / 1 |
| Primary / Secondary / Validation / Optional | 4 / 3 / 2 / 1 |
| Direct domain match / adjacent / broad discovery | 3 / 2 / 1 |
| Proven shipped code / verified advisory | 2 |
| Unusually interesting / surprising / ecosystem-shifting | 2 |
| `[BREAKING]` or `[SEC]` | 2 |
| `[FR]` | 1 |

### Item Shape

```json
{"source":"","title":"","date":"","dateISO":"2026-03-30","link":"","domain":"ai|devtools|web|security|repos","type":"release|advisory|blog|changelog|newsletter|repo","tag":"FR","layer":1,"whyInteresting":"","references":[{"label":"Primary source","url":"https://..."}]}
```

## JSON + HTML Output

The canonical validator is [scripts/report-schema.mjs](scripts/report-schema.mjs).
The builder is [scripts/build-report.mjs](scripts/build-report.mjs).
The template at [scripts/report-template.html](scripts/report-template.html) is **self-contained** (CSS + JS already embedded). It has a single placeholder: `__REPORT_DATA__`.

The browser-side script inside the template reads the embedded JSON from `<script id="report-data" type="application/json">` and renders the full report UI.

### Assembly steps

1. Build the report JSON object matching the schema in [dataStructure.md](dataStructure.md).
2. Save the draft input to `~/tmp/{timestamp}-whats-new.raw.json`.
3. Run:

   ```bash
   node skills/whats-new/scripts/build-report.mjs \
     --input ~/tmp/{timestamp}-whats-new.raw.json \
     --json-out ~/tmp/{timestamp}-whats-new.json \
     --output ~/tmp/{timestamp}-whats-new.html \
     --open
   ```

4. `build-report.mjs` validates and normalizes the input with [scripts/report-schema.mjs](scripts/report-schema.mjs).
5. The script writes the canonical JSON output to `~/tmp/{timestamp}-whats-new.json`.
6. The script copies [scripts/report-template.html](scripts/report-template.html) to `~/tmp/{timestamp}-whats-new.html`.
7. The script reads the saved JSON output, safely escapes `<`, and replaces the literal `__REPORT_DATA__` placeholder in the copied HTML.
8. The template JS reads the embedded JSON and renders the full report UI with search, filtering, sections, watchlist, and source audit.
9. Tell the user both final saved paths.

Use a stable timestamp such as `YYYYMMDD-HHmmss`.

If `zod` is missing in the skill folder, run `npm install --prefix skills/whats-new` once before building.

### Data schema

Full Zod schema, field guide, constraints, and a compact example are in [dataStructure.md](dataStructure.md). Key rules:

- `topItems` (3-5 hero cards) must **not** be duplicated in `sections[].items`.
- Every item should include 2-4 `references` when evidence exists (prefer primary + validation).
- Every item should include `domain` so the report can label and filter hero cards correctly.
- `heat` 80+ = HOT badge, 50-79 = WARM, <50 = no badge.
- All 5 sections always present (set `quiet: true` + `quietMsg` when empty).
- `window` computed from today minus chosen window label (`24h` / `7d` / `14d` / `30d`).

Return 5-15 strong items, not a noisy dump. Name the source. Explain impact, not just what changed. Flag uncertainty. If a domain is quiet, say so. In `comprehensive` mode, include enough `sourcesChecked` coverage to prove the sweep happened, and make the references visibly auditable.

## Source Overrides

OPML file → Layer 0. Explicit additions ("also check X"). Domain narrowing ("only A and D"). User-provided source lists always outrank defaults from `sources.md`.
