# Report Data Schema

The only template placeholder is `__REPORT_DATA__`. Replace it with a JSON object that matches this schema.

1. Build a draft report object.
2. Validate and normalize it with the schema in `src/report-schema.ts` via `build-report`.
3. Save the canonical JSON artifact.
4. Load `scripts/report-template.html`.
5. Replace `__REPORT_DATA__` with the validated JSON string and write the final HTML.

Helper modules stay in `src/` and are bundled into the runnable CLI scripts. `scripts/` only contains generated entrypoints plus the final HTML template.

## Zod Schema

```typescript
import { z } from "zod";

const DomainId = z.enum(["ai", "devtools", "web", "security", "repos", "cross"]);
const ItemType = z.enum(["release", "advisory", "blog", "changelog", "newsletter", "repo"]);

const ContentEvidence = z.object({
  method: z.literal("full-page"),
  chars: z.number().int().min(200),
  fetchedAt: z.string().datetime({ offset: true }).optional()
});

const Item = z.object({
  domain: DomainId,
  type: ItemType,
  title: z.string(),
  shortTitle: z.string().optional(),
  link: z.string().url(),
  source: z.string(),
  sourceUrl: z.string().url().optional(),
  summary: z.string(),
  shortDescription: z.string().optional(),
  whyImportant: z.string().optional(),
  whyInteresting: z.string().optional(),
  references: z
    .array(
      z.union([
        z.string().url(),
        z.object({
          label: z.string().optional(),
          title: z.string().optional(),
          source: z.string().optional(),
          url: z.string().url(),
          kind: z.string().optional()
        })
      ])
    )
    .default([]),
  date: z.string(),
  dateISO: z.string().date(),
  heat: z.number().int().min(0).max(100),
  layer: z.number().int().min(0).max(4).optional(),
  stars: z.string().optional(),
  imageUrl: z.string().url().optional(),
  contentEvidence: ContentEvidence
});

const Section = z.object({
  id: DomainId,
  name: z.string(),
  icon: z.string(),
  iconClass: z.enum(["si-ai", "si-dt", "si-web", "si-sec", "si-repo", "si-cross", "si-neutral"]),
  quiet: z.boolean(),
  quietMsg: z.string().optional(),
  items: z.array(Item).default([])
});

const SourceCheck = z.object({
  source: z.string(),
  status: z.string(),
  found: z.union([z.boolean(), z.number().int().min(0), z.string()]),
  notes: z.string().default(""),
  url: z.string().url().optional(),
  domain: DomainId.optional(),
  category: z.string().optional()
});

const ReportData = z.object({
  window: z.string(),
  windowLabel: z.enum(["24h", "7d", "14d", "30d"]),
  generated: z.string().date(),
  tldr: z.string().min(120),
  topItems: z.array(Item).min(3).max(30),
  sections: z.array(Section).min(5).max(6),
  sourcesChecked: z.array(SourceCheck).default([])
});
```

## Example

```json
{
  "window": "Mar 28-Apr 3, 2026",
  "windowLabel": "7d",
  "generated": "2026-04-03",
  "tldr": "AI launch velocity stayed high, but the stronger pattern was broader: tooling kept improving operator workflows, security reporting stayed busy, and the repo layer kept producing useful practical signals.",
  "topItems": [
    {
      "domain": "ai",
      "type": "blog",
      "title": "OpenAI ships a new enterprise infrastructure update",
      "shortTitle": "OpenAI expands enterprise AI controls",
      "link": "https://openai.com/news/example",
      "source": "OpenAI",
      "sourceUrl": "https://openai.com/news/",
      "summary": "The release expands deployment controls and shifts more AI ops into managed enterprise workflows.",
      "shortDescription": "Enterprise AI deployment gets tighter governance and more managed operations.",
      "whyImportant": "It changes the operational baseline for teams deploying managed AI into production.",
      "whyInteresting": "It changes the operational baseline for teams deploying managed AI into production.",
      "references": [
        { "label": "OpenAI News", "url": "https://openai.com/news/example", "kind": "primary" }
      ],
      "date": "Apr 3",
      "dateISO": "2026-04-03",
      "heat": 92,
      "layer": 1,
      "imageUrl": "https://images.example.com/openai-enterprise.jpg",
      "contentEvidence": { "method": "full-page", "chars": 864 }
    }
  ],
  "sections": [
    { "id": "ai", "name": "AI", "icon": "A", "iconClass": "si-ai", "quiet": false, "items": [] },
    {
      "id": "devtools",
      "name": "Devtools",
      "icon": "D",
      "iconClass": "si-dt",
      "quiet": false,
      "items": []
    },
    {
      "id": "web",
      "name": "Web Platform",
      "icon": "W",
      "iconClass": "si-web",
      "quiet": true,
      "quietMsg": "No notable web platform changes in this window.",
      "items": []
    },
    {
      "id": "security",
      "name": "Security",
      "icon": "S",
      "iconClass": "si-sec",
      "quiet": false,
      "items": []
    },
    {
      "id": "repos",
      "name": "Repos",
      "icon": "R",
      "iconClass": "si-repo",
      "quiet": false,
      "items": []
    }
  ],
  "sourcesChecked": [
    {
      "source": "OpenAI News",
      "status": "checked",
      "found": 3,
      "notes": "Used as a primary source for enterprise and API platform changes.",
      "url": "https://openai.com/news/",
      "domain": "ai",
      "category": "website"
    }
  ]
}
```

## Constraints

| Rule                              | Detail                                                                                                               |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `topItems` exclusivity            | Hero stories must not also appear in `sections[].items`                                                              |
| `heat` ordering                   | Template sorts by `heat` first, then `dateISO`/`date`                                                                |
| `dateISO` format                  | `YYYY-MM-DD`                                                                                                         |
| `contentEvidence`                 | Required on every item: `method: "full-page"`, `chars >= 200`                                                        |
| `whyImportant` + `references`     | Required by the full-content build gate on every kept item; legacy `whyInteresting` is still accepted and normalized |
| `shortTitle` / `shortDescription` | Recommended for lower-heat items so the reader UI can stay compact without overwriting the original title/summary    |
| `imageUrl`                        | Optional; only when a strong story image is available                                                                |
| Section order                     | Always include `ai`, `devtools`, `web`, `security`, `repos`; optional `cross` may be appended                        |
| `quiet` sections                  | `quiet: true` + `quietMsg` when a domain has no notable items                                                        |
| `sourcesChecked`                  | Keep the audit trail for checked, blocked, stale, or skipped sources                                                 |
| Total items                       | 3–300 across `topItems` + all sections                                                                               |

## Authoring Notes

- Preserve original report data. Add concise display fields rather than replacing `title` or `summary`.
- Every kept story should explain why it matters now, not just what changed.

## Serialization

Serialize safely: `JSON.stringify(data).replace(/</g, "\\u003c")`, then replace `__REPORT_DATA__` in the template.
