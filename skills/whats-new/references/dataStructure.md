# Report Data Schema

The only template placeholder is `__REPORT_DATA__`. Replace it with a JSON object that matches this schema.

1. Build a draft report object.
2. Validate and normalize it with the schema in `src/report-schema.ts` via `build-report`.
3. Save the canonical JSON artifact.
4. Load `scripts/report-template.html`.
5. Replace `__REPORT_DATA__` with the validated JSON string and write the final HTML.

Helper modules stay in `src/` and are bundled into the runnable CLI scripts. `scripts/` only contains generated entrypoints plus the final HTML template.

The authoring input can stay focused on the editorial story fields. During normalization, the build adds derived metadata used by the HTML and downstream bots, including:

- item `theme`
- item `referenceCount`
- section `theme`
- section `stats`
- top-level `reportMeta`

## Zod Schema

```typescript
import { z } from "zod";

const DomainId = z.enum(["ai", "devtools", "web", "security", "repos", "cross"]);
const ItemType = z.enum(["release", "advisory", "blog", "changelog", "newsletter", "repo"]);
const THEME_ORDER = ["ai", "tech", "security", "repositories", "others"] as const;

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

## Example Authoring Input

```json
{
  "window": "Mar 28-Apr 3, 2026",
  "windowLabel": "7d",
  "generated": "2026-04-03",
  "tldr": "AI launch velocity stayed high, but the stronger pattern was broader: tooling kept improving operator workflows, security reporting stayed busy, and the repo layer kept producing useful practical signals across the week for engineers tracking both product and platform change.",
  "topItems": [
    {
      "domain": "ai",
      "type": "blog",
      "title": "OpenAI expands enterprise AI controls for production teams",
      "shortTitle": "OpenAI expands enterprise AI controls",
      "link": "https://example.com/ai-1",
      "source": "OpenAI",
      "sourceUrl": "https://openai.com/news/",
      "summary": "OpenAI published a product update describing new enterprise controls for managed AI deployments in production environments. The announcement landed online in late March 2026 and focuses on governance, rollout control, and operational safety for larger teams.",
      "shortDescription": "Enterprise AI deployment gets tighter governance and more managed operations.",
      "whyImportant": "The change matters because it shifts the baseline for how enterprises can govern production AI systems without building every control themselves.",
      "references": [
        { "label": "OpenAI News", "url": "https://example.com/ai-1", "kind": "primary" }
      ],
      "date": "Apr 3",
      "dateISO": "2026-04-03",
      "heat": 92,
      "contentEvidence": { "method": "full-page", "chars": 864 }
    },
    {
      "domain": "devtools",
      "type": "changelog",
      "title": "Node.js publishes a notable release train update",
      "link": "https://example.com/dev-1",
      "source": "Node.js",
      "sourceUrl": "https://nodejs.org/en/blog",
      "summary": "The Node.js project posted a release update covering supported versions, fixes, and maintenance guidance for developers this week. The release note was published on the official project blog and affects teams planning runtime upgrades.",
      "whyImportant": "Runtime release changes affect upgrade timing, compatibility planning, and operational risk for teams maintaining production services.",
      "references": [
        { "label": "Node.js Blog", "url": "https://example.com/dev-1", "kind": "primary" }
      ],
      "date": "Apr 2",
      "dateISO": "2026-04-02",
      "heat": 84,
      "contentEvidence": { "method": "full-page", "chars": 745 }
    },
    {
      "domain": "security",
      "type": "advisory",
      "title": "Security advisory highlights urgent patch window for maintainers",
      "link": "https://example.com/sec-1",
      "source": "Vendor Security",
      "sourceUrl": "https://example.com/security",
      "summary": "A security advisory published this week described a vulnerability affecting internet-facing deployments and recommended immediate patching. The notice identified the affected software, explained exposure conditions, and set the timing for mitigation.",
      "whyImportant": "Readers need to know quickly because patch timing and exposure details can directly affect production risk and incident response priorities.",
      "references": [
        { "label": "Security Advisory", "url": "https://example.com/sec-1", "kind": "primary" }
      ],
      "date": "Apr 1",
      "dateISO": "2026-04-01",
      "heat": 90,
      "contentEvidence": { "method": "full-page", "chars": 703 }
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
      "quiet": true,
      "quietMsg": "No notable repository shifts in this window.",
      "items": []
    }
  ],
  "sourcesChecked": [
    {
      "source": "OpenAI News",
      "status": "checked",
      "found": 1,
      "notes": "Used as a primary source for the lead AI story.",
      "url": "https://openai.com/news/",
      "domain": "ai",
      "category": "website"
    }
  ]
}
```

## Normalized Output Additions

After `build-report`, the canonical JSON may include extra derived fields such as:

- `reportMeta.totalItems`, `reportMeta.themeCounts`, `reportMeta.totalReferences`
- `sections[].theme`
- `sections[].stats.itemCount`, `sections[].stats.sourceCount`, `sections[].stats.referenceCount`
- `topItems[].theme`
- `topItems[].referenceCount`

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
- Authoring input must still satisfy the strict schema before normalization: the example above is intentionally valid as raw input.

## Serialization

Serialize safely: `JSON.stringify(data).replace(/</g, "\\u003c")`, then replace `__REPORT_DATA__` in the template.
