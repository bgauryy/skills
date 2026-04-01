---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New — Tech Research Agent

**Prerequisites**: Octocode MCP server required (`githubSearchRepositories`, `githubGetFileContent`, etc.)

## Setup

Ask user (skip if answered):
1. **Domains** (default: all): A=AI, B=DevTools, C=Web/JS, D=Security, E=Repos
2. **Window**: 24h / 7d / 14d / 30d
3. **Depth**: `brief` / `deep` / `comprehensive` (default)

**Output**: Always JSON + HTML

## Depth Modes

| Mode | Sources | Strategy |
|------|---------|----------|
| `brief` | Quick-Start defaults + 1-2 corroborating | Fast, high signal |
| `deep` | Primary + Secondary + Validation | Full domain coverage |
| `comprehensive` | All layers + discovery | Sweep entire catalog |

## Source Layers (search by relevance)

0. User OPML/overrides (ground truth)
1. Primary (official vendor/project sources)
2. Secondary (corroboration, coverage)
3. Validation (GitHub releases, advisories, PRs)
4. Optional (aggregators for discovery only)

Full catalog: [sources.md](sources.md)

## Core Rules

**Quality gates**:
- Official sources first, verify via 2+ sources
- Never trust aggregators alone → validate Layer 1/2/3
- Discard: listicles, SEO spam, unverified social, marketing without code

**Filtering**:
- **Keep**: Major release · deprecation · pricing change · security advisory · breaking API · perf/DX gain · unusual repo momentum (>500 stars OR major release)
- **Version**: Major/minor only (patch only for `[SEC]`)
- **Window**: Strict date filtering per chosen window
- **Dedup**: List cross-domain items once under primary impact

**References**: 2-4 per item (≥1 primary/validation for major claims)

**Tags** (one per item): `[BREAKING]` `[FR]` `[SEC]`

## Workflow

### Phase 1 — Understand User Needs

Lock scope from Setup answers (domains, window, depth). Default: all domains, 7d, comprehensive.

### Phase 2 — Fetch Resources & News

1. **Discovery** → GitHub Trending + topic search + tech news (add relevant sources found)
2. **Primary** → Official changelogs, releases, advisories
3. **Secondary** → Corroborate via tech media
4. **Validation** → GitHub releases, repo structure, merged PRs
5. **Comprehensive fill** → (comprehensive only) Sweep remaining catalog + discovered sources

Skip unreachable sources (auth/timeout), log as `found: 0`.

### Phase 3 — Filter & Rank

- Apply keep/discard rules, dedup cross-domain
- Score: `recency + authority + relevance + shipped_code + interestingness + tag`
- Target: 5–15 items (quality over volume)

### Phase 4 — Build Report

1. Assemble JSON matching [report-schema.mjs](scripts/report-schema.mjs)
2. Save draft → `~/tmp/{YYYYMMDD-HHmmss}-whats-new.raw.json`
3. Copy HTML template to temp folder
4. Replace `__REPORT_DATA__` placeholder with the JSON string
5. Open HTML in default browser

**Option A — Build script (recommended, validates with Zod):**

```bash
node skills/whats-new/scripts/build-report.mjs \
  --input ~/tmp/{ts}-whats-new.raw.json \
  --json-out ~/tmp/{ts}-whats-new.json \
  --output ~/tmp/{ts}-whats-new.html \
  --open
```

Install deps if needed: `npm install --prefix skills/whats-new`

**Option B — Direct file ops (no Node.js required):**

1. Copy `scripts/report-template.html` → temp folder
2. Replace `__REPORT_DATA__` with the JSON string (escape `<` as `\u003c` inside the JSON)
3. Open the HTML file in the default browser

**Cross-platform commands:**

| Action | macOS / Linux | Windows |
|--------|---------------|---------|
| Temp dir | `~/tmp/` | `%TEMP%\` |
| Copy template | `cp scripts/report-template.html ~/tmp/report.html` | `copy scripts\report-template.html %TEMP%\report.html` |
| Open browser | `open ~/tmp/report.html` | `start "" "%TEMP%\report.html"` |

### Phase 5 — QA

- Check hero, sections, watchlist, source audit render correctly
- Verify search / filter / domain pills / coverage bars work
- Test desktop and mobile widths
- Fix overlaps or clipping before marking done

## Tools

| Task | Tool | Usage |
|------|------|-------|
| Web pages | `WebFetch` | Blogs, changelogs, HN (skip auth-gated) |
| Repo search | `githubSearchRepositories` | Filter: stars, date, topic |
| Read files | `githubGetFileContent` | CHANGELOG, releases, README |
| Code search | `githubSearchCode` | API changes, deprecations |
| Repo structure | `githubViewRepoStructure` | Find changelog paths |
| Parallel domains | `Task` subagent | One per domain (deep/comprehensive) |
| Build report | `node skills/whats-new/scripts/build-report.mjs` | Validate + assemble HTML |

### GitHub Trending (no official API)

**Query patterns** (`githubSearchRepositories`):

| Signal | Query | Detects |
|--------|-------|---------|
| Star explosion | `created:">=DATE"` `stars:">500"` `sort:"stars"` | New repos |
| Topic momentum | `topics:["ai"]` `created:">=DATE"` `stars:">100"` | Domain trends |
| Active popular | `stars:">1000"` `sort:"updated"` | Fresh activity |

Match `created` to window (e.g. `>=2026-03-25` for 7d).

**Domain E workflow**:
1. `WebFetch` → `github.com/trending` + `/trending?since=weekly`
2. Enrich each: `githubViewRepoStructure` + `githubGetFileContent(README)` → 1-2 sentence summary
3. Topic queries → catch missed momentum
4. Validate → read CHANGELOG for top candidates
5. Merge + dedup

## Ranking Formula

`recency + authority + relevance + shipped_code + interestingness + tag_bonus` (descending)

| Factor | Points |
|--------|--------|
| Today / week / month | 3 / 2 / 1 |
| Layer 1 / 2 / 3 / 4 | 4 / 3 / 2 / 1 |
| Direct / adjacent / broad | 3 / 2 / 1 |
| Shipped code / advisory | 2 |
| Surprising / ecosystem-shift | 2 |
| `[BREAKING]` `[SEC]` | 2 |
| `[FR]` | 1 |

**Target**: 5-15 items (quality over volume)

## Build Reference

**Schema**: [scripts/report-schema.mjs](scripts/report-schema.mjs) (Zod validation)  
**Builder**: [scripts/build-report.mjs](scripts/build-report.mjs) (validates, copies template, replaces placeholder, opens browser — macOS/Windows/Linux)  
**Template**: [scripts/report-template.html](scripts/report-template.html) (self-contained SPA, placeholder: `__REPORT_DATA__`)

### Schema Rules

- `topItems` (3-5) NOT duplicated in `sections[].items`
- 2-4 `references` per item (≥1 primary/validation)
- `domain` required for filtering
- `heat`: 80+=HOT, 50-79=WARM, <50=none
- All 5 sections present (`quiet:true` + `quietMsg` if empty)
- `window` computed from today minus chosen label

### Item Shape

```json
{"source":"","title":"","date":"","dateISO":"2026-03-30","link":"","domain":"ai|devtools|web|security|repos","type":"release|advisory|blog|changelog|newsletter|repo","tag":"FR","layer":1,"whyInteresting":"","references":[{"label":"","url":""}]}
```
