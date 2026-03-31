---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New

## Domains

- **A** — AI / model releases
- **B** — Developer tools / infrastructure
- **C** — Web platform / JS / browsers / frameworks
- **D** — Security / incidents
- **E** — GitHub repos / releases / changelogs

Default: all five.

## First Question

Ask (skip if already answered):
1. Domains? (A / B / C / D / E)
2. Window? (24h / 7d / 14d / 30d)
3. Depth? (`brief` / `deep` / `comprehensive`)

Output is always `html`.
Default depth: `comprehensive`.
If the user says "all", "check all resources", or equivalent, treat that as `comprehensive` and sweep the full relevant catalog.

## Output Modes

- `brief` — Use Quick-Start defaults plus the strongest 1-2 corroborating sources per chosen domain. Fast sweep, high signal only. Still output HTML.
- `deep` — Walk all `Primary` and `Secondary` sources for chosen domains, then validate major claims with repo/release evidence. Output HTML.
- `comprehensive` — Search the full source catalog for chosen domains in relevance order. Check every listed `Primary`, `Secondary`, and relevant `Validation` source in `sources.md`, then `Optional` sources for net-new signal and to confirm quiet domains. Output HTML.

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
- HTML-only: always generate the HTML report, save it, and open it immediately in the default browser.
- References are mandatory: every kept item must show 2-4 explicit references when available, with at least one primary or validation reference for major claims.
- **Version delta**: Major/minor only. Patch only if `[SEC]`.
- **Repo velocity**: >500 stars in window OR major/minor release OR unusually strong commit/release activity with shipped code.
- **Time window**: Restrict every query to the chosen window. Security: extract affected + fixed versions. GitHub: filter by release/push/merge date.
- **Dedup**: Cross-domain items listed once under primary impact.
- **Comprehensive means comprehensive**: if the user asks for `comprehensive`, do not stop at defaults. Sweep the full relevant catalog and record all checked sources.
- Prefer major new and interesting new: promote surprising launches, meaningful platform shifts, unusually strong repo momentum, and changes likely to alter how builders work in practice.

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

1. **Resolve scope** — Lock domains, window, and output mode. Output format is always HTML. Apply user overrides first.
2. **Discovery scan** — Check cross-domain discovery sources only to surface candidate topics. If `daily.dev` or another aggregator is unreachable, skip and log it.
3. **Primary sweep** — Search the chosen domains' `Primary` sources in relevance order. Prefer release notes, changelogs, advisories, and vendor blogs over commentary.
4. **Secondary corroboration** — Use `Secondary` sources to confirm importance, fill gaps, or catch items missed by vendors.
5. **Validation sweep** — Use GitHub releases, repo structure, release notes, merged PRs, and advisories to prove shipped code, migrations, or fixes.
6. **Comprehensive fill** — Only in `comprehensive` mode, continue through all remaining relevant sources from `sources.md` even if you already have enough strong items.
7. **Filter** — Apply all keep/discard rules. Deduplicate across domains.
8. **Rank** — Score by recency, authority, direct relevance, shipped-code evidence, impact tag, and interestingness. Top 5-15 survive.
9. **Write** — For each surviving item include tag, source, link, date, why it matters, and explicit references.

If a source is unreachable (auth wall, timeout, 4xx/5xx), skip it, note it in `sourcesChecked` with `found: 0`, and move on.

## Tools

Map each research step to the right tool:

| Step | Tool | Notes |
|------|------|-------|
| Fetch web pages (blogs, changelogs, HN) | `WebFetch` | Returns markdown. May fail on auth-gated sites — skip and note. |
| Search GitHub repos | `githubSearchRepositories` (Octocode) | Filter by stars, pushed date, topic. |
| Read GitHub files (CHANGELOG, releases) | `githubGetFileContent` (Octocode) | Verify shipped code vs marketing. |
| Search code across repos | `githubSearchCode` (Octocode) | Find specific API changes, deprecations, migration clues. |
| Check repo structure | `githubViewRepoStructure` (Octocode) | Look for `CHANGELOG.md`, `releases/`, `docs/changelog/`. |
| Parallel domain research | `Subagent` | Launch one subagent per domain for deep/comprehensive runs. Each subagent uses `WebFetch` + Octocode. |
| Write HTML report | file editing tools | Assemble the template after research completes. |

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
{"source":"","title":"","date":"","dateISO":"2026-03-30","link":"","domain":"A-E","type":"release|advisory|blog|changelog|newsletter|repo","tag":"[FR]","layer":1,"whyInteresting":"","references":[{"label":"Primary source","url":"https://..."}]}
```

## HTML Output

Always assemble a self-contained report from three source files in [scripts/](scripts/):

| File | Contains | Placeholder |
|------|----------|-------------|
| [report-template.html](scripts/report-template.html) | HTML shell | `__REPORT_STYLE__`, `__REPORT_SCRIPT__` |
| [report-style.css](scripts/report-style.css) | All CSS | — |
| [report-render.js](scripts/report-render.js) | All JS | `__REPORT_DATA__` |

### Assembly steps

1. Read all three files from `scripts/`.
2. Build the JSON data object matching the schema below.
3. In `report-render.js` content, replace `__REPORT_DATA__` with the JSON.
4. In `report-template.html` content, replace `__REPORT_STYLE__` with the CSS and `__REPORT_SCRIPT__` with the JS (from step 3).
5. Expand `~` to the user's home directory and write the assembled HTML to `~/tmp/{timestamp}-whats-new.html`.
6. Create `~/tmp` first if it does not exist.
7. Open the generated file in the default browser immediately using the host OS default-open command. Prefer a generic default-browser flow; if examples help, use `open` on macOS, `xdg-open` on Linux, and `start` or `explorer.exe` on Windows-compatible environments.
8. Tell the user the final saved path.

Use a stable timestamp such as `YYYYMMDD-HHmmss`.

### JSON Schema

```json
{
  "window": "Mar 24–31, 2026",
  "windowLabel": "7d",
  "generated": "2026-03-31",
  "tldr": "One-line hot summary of the entire window.",
  "domains": ["AI", "Devtools", "Web Platform", "Security", "Repos"],
  "topItems": [{ "...same shape as section items..." }],
  "sections": [
    {
      "id": "ai", "name": "AI", "icon": "A", "iconClass": "si-ai",
      "quiet": false, "quietMsg": "",
      "items": [
        {
          "tag": "FR|SEC|BREAKING",
          "title": "...",
          "link": "https://...",
          "source": "source name",
          "sourceUrl": "https://...",
          "summary": "Why it matters. Be opinionated.",
          "whyInteresting": "Why this is notable beyond routine release churn.",
          "date": "Mar 30",
          "dateISO": "2026-03-30",
          "heat": 85,
          "subjects": ["inference", "local-ai"],
          "stars": "",
          "references": [
            { "label": "Primary source", "url": "https://..." },
            { "label": "Validation", "url": "https://..." }
          ]
        }
      ]
    }
  ],
  "watchlist": [{ "title": "...", "summary": "..." }],
  "sourcesChecked": [
    {
      "name": "Hacker News",
      "url": "https://...",
      "domain": "cross",
      "layer": "discovery",
      "found": 8,
      "status": "checked",
      "notes": "Surfaced 2 candidate items"
    }
  ]
}
```

### topItems

`topItems` are the 3-5 highest-scored items promoted to hero cards. They must **not** be duplicated inside `sections[].items` — they appear only in `topItems`.

### References

Every `topItems[]` and `sections[].items[]` entry must include a `references` array when evidence exists. Prefer:
1. a primary source
2. a validation source
3. a strong secondary source only when it adds context

Do not leave major claims with a single weak reference if stronger evidence is available.

### Window date range

Compute `window` from today's date minus the chosen window label:
- `24h` → "Mar 31, 2026"
- `7d` → "Mar 24–31, 2026"
- `14d` → "Mar 17–31, 2026"
- `30d` → "Mar 1–31, 2026"

Use the actual current date at generation time.

### Section iconClass values

`si-ai`, `si-dt`, `si-web`, `si-sec`, `si-repo`

### Field guide

| Field | Purpose |
|-------|---------|
| `tldr` | One bold sentence summarizing the window. Shown as a banner. |
| `dateISO` | ISO 8601 date (`YYYY-MM-DD`). Used for chronological sorting. The `date` field is display-only (e.g. "Mar 30"). |
| `heat` | 0–100 hotness score. 80+ = HOT badge. Drives the left-edge color bar on cards. Based on authority, recency, severity, star velocity, and community buzz. |
| `whyInteresting` | One short sentence on why the item is unusually notable, surprising, or worth attention now. |
| `subjects` | 1–3 topic tags per item (e.g. `supply-chain`, `agents`, `inference`). Shown as pills. |
| `stars` | Repo star velocity string (e.g. `"+16.3K this week"`). Green badge on card. |
| `references` | 2-4 explicit evidence links per item when available. Shown directly on cards/heroes. |
| `sourcesChecked` | Every source visited during research. Green dot = found items, gray = checked but empty. Include layer/status/notes when useful. Shown in collapsible panel. |

Return 5-15 strong items, not a noisy dump. Name the source. Explain impact, not just what changed. Flag uncertainty. If a domain is quiet, say so. In `comprehensive` mode, include enough `sourcesChecked` coverage to prove the sweep happened, and make the references visibly auditable.

## Source Overrides

OPML file → Layer 0. Explicit additions ("also check X"). Domain narrowing ("only A and D"). User-provided source lists always outrank defaults from `sources.md`.
