---
name: whats-new
description: Researches what is new in AI, developer tools, web platform, security, and notable repositories. Use when the user asks for whats-new, latest updates, recent releases, tech news, AI news, changelogs, repo updates, or trend scanning.
---

# What's New — Tech Research Agent

**Goal**: Ask for scope once, sweep RSS + cataloged sources, preserve the full research trail, produce a validated JSON report and an HTML report, then open the HTML in the default browser.

## Quick Input

Ask once, only for values the user did not provide:

1. **Domains**: A=AI, B=DevTools, C=Web/JS, D=Security, E=Repos. Default: all
2. **Window**: `24h` / `7d` / `14d` / `30d`. Default: `7d`
3. **Depth**: `brief` / `deep` / `comprehensive`. Default: `deep`

## Non-Negotiables

1. Run RSS discovery first with `fetch-rss.mjs`.
2. Run `catalog-sources.mjs` before manual browsing so the full source inventory is explicit.
3. Treat `references/sources.md` as the baseline catalog, not a suggestion.
4. Use official/product/project sources first; use secondary sources to validate or widen coverage.
5. Read the full canonical page before writing a kept item summary. RSS snippets are discovery-only.
6. When a source is a daily digest hub, open the dated daily post for the reporting window rather than summarizing the landing page.
7. Every kept item must include:
   - `summary` based on full-page content
   - `whyImportant` (or legacy `whyInteresting`) that explains why the story matters to the reader
   - `references`
   - `contentEvidence.method = "full-page"`
8. `topItems` are the top stories. `sourcesChecked` must be detailed enough for the report to surface top sources. Item `references` should be strong enough to surface top resources.
9. Do not silently drop failed/blocked sources. Record them in `sourcesChecked` with `status`, `found`, and `notes`.
10. Do not remove richer collected data just to make the reader UI shorter. Keep original item fields in JSON, then add concise display fields such as `shortTitle` and `shortDescription` when needed.
11. Low-heat stories still need useful editorial framing. Add concise title/description copy for them without overwriting the original `title` or `summary`.
12. Finish only when JSON exists, HTML exists, and browser open was attempted.

## Workflow

### 1) Lock Scope

Use defaults when missing: `domains=all`, `window=7d`, `depth=deep`.

### 2) Fetch RSS First

```bash
yarn --cwd skills/whats-new fetch-rss \
  --window {window} \
  --json-out ~/tmp/{ts}-whats-new-rss.json
```

Use this output as the discovery backbone:

- `summary` tells you where the volume is
- `feeds` shows which feeds are active, empty, or stale
- `items` gives you the candidate pool for top stories

### 3) Build The Source Checklist

```bash
yarn --cwd skills/whats-new catalog-sources \
  --json-out ~/tmp/{ts}-whats-new-catalog.json
```

Use the catalog to make sure websites, RSS feeds, repos, and custom resources all show up in `sourcesChecked`.

### 4) Research The Gaps

For each selected domain:

1. Review the RSS candidate pool.
2. Manually check cataloged websites that do not expose RSS.
3. Validate repo/release claims with Octocode GitHub tools.
4. Log blocked or skipped resources explicitly.

Prefer Octocode for GitHub data and local scripts for catalog/RSS work. Use direct web fetching for non-GitHub sources.

When changing the local tooling:

- edit TypeScript in `src/`
- regenerate runnable artifacts in `scripts/` with `yarn --cwd skills/whats-new build:scripts`
- treat `scripts/` as built output, not the authoring source

### 5) Filter + Rank

Rank by recency, authority, shipped impact, and usefulness to a senior engineer.

Keep broadly useful signal:

- launches and releases
- product changes and deprecations
- advisories and incidents
- notable posts and research
- repo momentum and release notes
- infrastructure, pricing, and platform shifts

Minimum output floors:

- `brief`: 15+ items
- `deep`: 30+ items
- `comprehensive`: 50+ items

Quality gates:

- `tldr`: 2-5 sentences, 120+ chars, editorial not fragmentary
- item `summary`: usually 2-4 sentences, 120+ chars
- item `whyImportant`: 1-2 sentences that explain why the story matters now
- low-heat items should still carry concise display copy via `shortTitle` and `shortDescription`
- hero `topItems` must not be duplicated inside sections
- preserve richer upstream fields in the JSON even if the reader UI uses shorter display text

### 6) Verify RSS Health

```bash
yarn --cwd skills/whats-new check-rss \
  --window-label {window} \
  --json-out ~/tmp/{ts}-whats-new-rss-check.json
```

Use this to catch stale, empty, or broken feeds before finalizing the report.

### 7) Build And Open The Report

```bash
yarn --cwd skills/whats-new build-report \
  --input ~/tmp/{ts}-whats-new.raw.json \
  --json-out ~/tmp/{ts}-whats-new.json \
  --output ~/tmp/{ts}-whats-new.html \
  --require-full-content \
  --open
```

If dependencies are missing:

```bash
yarn --cwd skills/whats-new install
```

Fallback only if needed:

1. Copy `scripts/report-template.html`
2. Replace `__REPORT_DATA__`
3. Open the HTML manually

## Keep Nearby

- `references/sources.md`: source catalog
- `references/dataStructure.md`: schema guide
- `src/`: editable TypeScript + HTML source
- `scripts/`: bundled/minified runnable artifacts
- `src/report-schema.ts`: schema source of truth
- `scripts/fetch-rss.mjs`: RSS discovery
- `scripts/catalog-sources.mjs`: source inventory
- `scripts/check-rss.mjs`: feed health verification
- `scripts/build-report.mjs`: validation + HTML generation
- `scripts/report-template.html`: self-contained UI
