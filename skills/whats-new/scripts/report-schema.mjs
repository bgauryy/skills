import { z } from "zod";

export const DOMAIN_ORDER = ["ai", "devtools", "web", "security", "repos"];
export const SOURCE_DOMAIN_ORDER = ["cross", ...DOMAIN_ORDER];

export const DomainId = z.enum(DOMAIN_ORDER);
export const SourceDomainId = z.enum(SOURCE_DOMAIN_ORDER);
export const ItemType = z.enum(["release", "advisory", "blog", "changelog", "newsletter", "repo"]);
export const ImpactTag = z.enum(["FR", "SEC", "BREAKING"]);
export const SourceLayer = z.enum(["discovery", "primary", "secondary", "validation", "optional"]);
export const SourceStatus = z.enum(["checked", "skipped", "auth-wall", "timeout", "error"]);
export const IconClass = z.enum(["si-ai", "si-dt", "si-web", "si-sec", "si-repo"]);

export const Reference = z.object({
  label: z.string().min(1),
  url: z.string().url()
});

export const ContentEvidence = z.object({
  method: z.literal("full-page"),
  chars: z.number().int().min(200),
  fetchedAt: z.string().datetime({ offset: true }).optional()
});

export const Item = z.object({
  domain: DomainId,
  type: ItemType,
  tag: ImpactTag,
  title: z.string().min(1),
  link: z.string().url(),
  source: z.string().min(1),
  sourceUrl: z.string().url().optional(),
  summary: z.string().min(1),
  whyInteresting: z.string().min(1),
  date: z.string().min(1),
  dateISO: z.string().date(),
  heat: z.number().int().min(0).max(100),
  layer: z.number().int().min(0).max(4).optional(),
  subjects: z.array(z.string().min(1)).min(1).max(8),
  stars: z.string().optional(),
  references: z.array(Reference).min(1).max(12),
  contentEvidence: ContentEvidence
});

export const Section = z.object({
  id: DomainId,
  name: z.string().min(1),
  icon: z.string().min(1),
  iconClass: IconClass,
  quiet: z.boolean(),
  quietMsg: z.string().optional(),
  items: z.array(Item).default([])
}).superRefine((section, ctx) => {
  if (section.quiet && section.items.length > 0) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: "Quiet sections must not include items.",
      path: ["items"]
    });
  }
});

export const WatchlistEntry = z.object({
  title: z.string().min(1),
  summary: z.string().min(1),
  link: z.string().url().optional()
});

export const SourceChecked = z.object({
  name: z.string().min(1),
  url: z.string().url(),
  domain: SourceDomainId,
  layer: SourceLayer,
  found: z.number().int().min(0),
  status: SourceStatus,
  notes: z.string().optional()
});

export const ReportData = z.object({
  window: z.string().min(1),
  windowLabel: z.enum(["24h", "7d", "14d", "30d"]),
  generated: z.string().date(),
  tldr: z.string().min(1),
  topItems: z.array(Item).min(3).max(30),
  sections: z.array(Section).length(DOMAIN_ORDER.length),
  watchlist: z.array(WatchlistEntry).default([]),
  sourcesChecked: z.array(SourceChecked).default([])
}).superRefine((data, ctx) => {
  const ids = data.sections.map((section) => section.id);
  const uniqueIds = new Set(ids);

  if (uniqueIds.size !== DOMAIN_ORDER.length) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: "Sections must contain each domain exactly once.",
      path: ["sections"]
    });
  }

  const missing = DOMAIN_ORDER.filter((id) => !uniqueIds.has(id));
  if (missing.length > 0) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: `Missing required sections: ${missing.join(", ")}.`,
      path: ["sections"]
    });
  }

  const sectionLinks = new Set(
    data.sections.flatMap((section) => section.items.map((item) => item.link))
  );
  const duplicatedHeroLinks = data.topItems
    .map((item) => item.link)
    .filter((link) => sectionLinks.has(link));

  if (duplicatedHeroLinks.length > 0) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: "Hero items must not be duplicated inside section items.",
      path: ["topItems"]
    });
  }

  const totalItems =
    data.topItems.length +
    data.sections.reduce((sum, section) => sum + section.items.length, 0);

  if (totalItems < 3 || totalItems > 300) {
    ctx.addIssue({
      code: z.ZodIssueCode.custom,
      message: "Total item count must stay between 3 and 300.",
      path: ["sections"]
    });
  }
});

export function normalizeReportData(input) {
  const parsed = ReportData.parse(input);
  const sectionMap = new Map(parsed.sections.map((section) => [section.id, section]));

  return {
    ...parsed,
    sections: DOMAIN_ORDER.map((id) => sectionMap.get(id))
  };
}
