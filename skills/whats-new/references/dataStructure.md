# Report Data Schema

The executable source of truth lives in `scripts/report-schema.mjs`.
The HTML template at `scripts/report-template.html` is self-contained (CSS + JS embedded).
The **only** placeholder is `__REPORT_DATA__` — replace it with a JSON object matching this schema.

Recommended flow:

1. Build a draft report object.
2. Validate and normalize it with `scripts/report-schema.mjs`.
3. Save the canonical JSON artifact.
4. Load `scripts/report-template.html`.
5. Replace `__REPORT_DATA__` with the saved JSON payload and write the final HTML.

## Zod Schema

```typescript
import { z } from "zod";

const DomainId = z.enum(["ai", "devtools", "web", "security", "repos"]);
const ItemType = z.enum(["release", "advisory", "blog", "changelog", "newsletter", "repo"]);
const ImpactTag = z.enum(["FR", "SEC", "BREAKING"]);
const SourceLayer = z.enum(["discovery", "primary", "secondary", "validation", "optional"]);
const SourceStatus = z.enum(["checked", "skipped", "auth-wall", "timeout", "error"]);

const Reference = z.object({
  label: z.string(),               // "Primary source", "Validation", "GitHub Release"
  url:   z.string().url(),
});

const Item = z.object({
  domain:         DomainId,                           // lets the UI color/filter hero items
  type:           ItemType,
  tag:            ImpactTag,                          // template renders [FR] / [SEC] / [BREAKING]
  title:          z.string(),
  link:           z.string().url(),
  source:         z.string(),                          // "Hacker News", "OpenAI Blog"
  sourceUrl:      z.string().url().optional(),
  summary:        z.string(),                          // why it matters — opinionated
  whyInteresting: z.string().min(1),                   // required: why this is important
  date:           z.string(),                          // display: "Mar 30"
  dateISO:        z.string().date(),                   // "2026-03-30" — used for sort
  heat:           z.number().int().min(0).max(100),    // 80+ = HOT badge
  layer:          z.number().int().min(0).max(4).optional(),
  subjects:       z.array(z.string()).min(1).max(8),   // topic pills
  stars:          z.string().optional(),                // repo velocity: "+16.3K this week"
  references:     z.array(Reference).min(1).max(12),   // required evidence links
  contentEvidence: z.object({
    method: z.literal("full-page"),                          // kept report items must be full-page summaries
    chars: z.number().int().min(200),                        // extracted body length guardrail
    fetchedAt: z.string().datetime({ offset: true }).optional()
  }),
});

const Section = z.object({
  id:        DomainId,
  name:      z.string(),        // "AI", "Devtools", "Web Platform", "Security", "Repos"
  icon:      z.string(),        // single char: "A", "D", "W", "S", "R"
  iconClass: z.enum(["si-ai", "si-dt", "si-web", "si-sec", "si-repo"]),
  quiet:     z.boolean(),       // true = domain had no notable items
  quietMsg:  z.string().optional(),  // shown when quiet=true
  items:     z.array(Item).default([]),
});

const WatchlistEntry = z.object({
  title:   z.string(),
  summary: z.string(),
  link:    z.string().url().optional(),
});

const SourceChecked = z.object({
  name:   z.string(),           // "Hacker News"
  url:    z.string().url(),
  domain: z.enum(["cross", "ai", "devtools", "web", "security", "repos"]),
  layer:  SourceLayer,
  found:  z.number().int(),     // items surfaced from this source
  status: SourceStatus,
  notes:  z.string().optional(),
});

const ReportData = z.object({
  window:         z.string(),                  // "Mar 24–31, 2026"
  windowLabel:    z.enum(["24h", "7d", "14d", "30d"]),
  generated:      z.string().date(),           // "2026-03-31"
  tldr:           z.string().min(120),         // multi-sentence editorial summary for hero
  topItems:       z.array(Item).min(3).max(30), // hero cards — NOT duplicated in sections
  sections:       z.array(Section).length(5),  // one per domain, in order
  watchlist:      z.array(WatchlistEntry).default([]),
  sourcesChecked: z.array(SourceChecked).min(1), // at least one audited source is required
});
```

## Compact Example

```json
{
  "window": "Mar 24–31, 2026",
  "windowLabel": "7d",
  "generated": "2026-03-31",
  "tldr": "Frontier model launches dominated the week, but the broader signal was just as important: developer tooling kept shipping smaller but meaningful operational gains, security feeds stayed active, and the repo ecosystem showed steady release velocity. The report should feel like a short executive brief, not a one-line headline.",
  "topItems": [
    {
      "tag": "FR",
      "domain": "ai",
      "type": "blog",
      "title": "GPT-5 Released",
      "link": "https://openai.com/blog/gpt-5",
      "source": "OpenAI Blog",
      "sourceUrl": "https://openai.com/blog",
      "summary": "2x context, native tool use, 40% cost reduction.",
      "whyInteresting": "Largest capability jump since GPT-4.",
      "date": "Mar 28",
      "dateISO": "2026-03-28",
      "heat": 95,
      "layer": 1,
      "subjects": ["models", "inference"],
      "references": [
        { "label": "Blog post", "url": "https://openai.com/blog/gpt-5" },
        { "label": "API changelog", "url": "https://platform.openai.com/docs/changelog" }
      ]
    }
  ],
  "sections": [
    {
      "id": "ai", "name": "AI", "icon": "A", "iconClass": "si-ai",
      "quiet": false, "items": []
    },
    {
      "id": "devtools", "name": "Devtools", "icon": "D", "iconClass": "si-dt",
      "quiet": false, "items": []
    },
    {
      "id": "web", "name": "Web Platform", "icon": "W", "iconClass": "si-web",
      "quiet": true, "quietMsg": "No notable web platform changes this week.", "items": []
    },
    {
      "id": "security", "name": "Security", "icon": "S", "iconClass": "si-sec",
      "quiet": false, "items": []
    },
    {
      "id": "repos", "name": "Repos", "icon": "R", "iconClass": "si-repo",
      "quiet": false, "items": []
    }
  ],
  "watchlist": [
    { "title": "Bun 1.3 RC", "summary": "Windows ARM support and node:test compat landing soon.", "link": "https://bun.sh/blog" }
  ],
  "sourcesChecked": [
    {
      "name": "Hacker News",
      "url": "https://news.ycombinator.com",
      "domain": "cross",
      "layer": "discovery",
      "found": 3,
      "status": "checked",
      "notes": "Surfaced GPT-5 and lodash advisory"
    }
  ]
}
```

## Key Constraints

| Rule | Detail |
|------|--------|
| `topItems` exclusivity | Hero items are the top stories and must NOT also appear in `sections[].items` |
| `domain` on each item | Required so the web app can color, filter, and label hero cards consistently |
| `tag` format | Store raw values (`FR`, `SEC`, `BREAKING`); the template renders the bracketed label |
| `heat` thresholds | 80+ = red HOT badge, 50-79 = orange WARM, <50 = blue/gray |
| `dateISO` format | `YYYY-MM-DD` — drives chronological sort |
| `whyInteresting` | Required on every item; explicit reason this update matters |
| `references` | Required on every item (1-12); at least one primary/validation for major claims |
| `contentEvidence` | Required on every item with `method: "full-page"` and `chars >= 200` |
| `tldr` | Write a multi-sentence editorial summary (120+ chars), not a short label |
| Section order | ai, devtools, web, security, repos — always all 5 present |
| `quiet` sections | Set `quiet: true` + `quietMsg` when a domain has nothing notable |
| `sourcesChecked` | At least one entry is required; in normal runs it should cover the whole attempted sweep and support top-sources summaries |
| `references` as resources | The template also uses item reference links to surface top resources/reference hosts |
| Total items | 3-300 items across topItems + all sections combined; keep all strong signals, do not over-trim |

## Serialization Note

When embedding the JSON into `scripts/report-template.html`, serialize safely so HTML cannot break the inline payload.

- Recommended: `JSON.stringify(data).replace(/</g, "\\u003c")`
- Then replace the literal placeholder `__REPORT_DATA__` in the template with that escaped JSON string.
