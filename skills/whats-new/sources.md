# Source Catalog

Organized for relevance-first execution. Use this file as the operating order for `brief`, `deep`, and `comprehensive` runs.

Default stance: `comprehensive` unless the user clearly asks for a lighter sweep.

## How To Use This Catalog

1. Apply user overrides first.
2. Use cross-domain discovery sources only to surface candidates.
3. Search the chosen domain's `Primary` sources in listed order.
4. Use `Secondary` sources for corroboration and coverage.
5. Use `Validation` sources to prove shipped code, real releases, advisories, migrations, or repo momentum.
6. Use `Optional` sources only after higher-value sources are exhausted.
7. For every kept item, capture 2-4 explicit references when available, preferring primary + validation evidence.

If the user says "all", "check all resources", or equivalent, sweep the full relevant catalog and log every visited source in `sourcesChecked`.

For GitHub-backed checks, prefer Octocode GitHub tools over browsing GitHub directly.

## Source Diversity Guardrails

Use these rules in every run to keep coverage unified and avoid over-concentration from one place:

1. During domain-primary scans, avoid stacking one publisher. Use at most one source per publisher first, then return only if needed for confirmation.
2. For AI specifically, treat OpenAI Blog and OpenAI Changelog as alternates by default (use both only when the item requires both product + API evidence).
3. In the final report, keep at least 3 distinct hostnames across the top 5 kept items.
4. Do not let one hostname contribute more than 40% of all explicit references.
5. If an update appears in multiple aggregators, cite the original primary source plus one validation source; do not keep duplicate aggregator citations.
6. For Repos & Releases, include at least one non-GitHub discovery source before finalizing the section.

## Comprehensive Sweep Order

If the user asks for `comprehensive`, do all of the following:

1. Check the cross-domain discovery list.
2. For every chosen domain, check every `Primary` source.
3. For every chosen domain, check every `Secondary` source.
4. For every surfaced item, check all relevant `Validation` sources.
5. Only then use `Optional` sources to catch net-new items or confirm quiet domains.
6. Record every visited source in `sourcesChecked`, even if it yields zero items.
7. Prefer major new and interesting new: promote major launches, surprising platform shifts, unusual repo momentum, and updates likely to change how builders work.

## Evidence Standard

For each kept item:

1. Prefer one primary source.
2. Add one validation source whenever possible.
3. Use secondary sources for context, not as sole proof.
4. Show references explicitly in the report, not only in a hidden source log.

## Quick-Start Defaults

| Domain | Primary defaults | Secondary defaults | Validation defaults |
|--------|------------------|--------------------|---------------------|
| **A** AI | OpenAI Blog **or** OpenAI Changelog, Anthropic News, Google AI Blog | AINews, Latent.Space, HF Daily Papers | `huggingface/transformers`, `ollama/ollama`, `openai/openai-python` |
| **B** Devtools | Vercel Changelog, Cloudflare Blog, Node.js Blog, Bun Blog | TLDR DevOps, InfoQ, The New Stack | `nodejs/node`, `oven-sh/bun`, `pnpm/pnpm`, `biomejs/biome` |
| **C** Web | Chrome Developers Blog, WebKit Blog, MDN Blog, TC39 Proposals | JavaScript Weekly, Frontend Focus, Bytes.dev | `tc39/proposals`, `whatwg/html`, `mdn/browser-compat-data`, `web-platform-dx/web-features` |
| **D** Security | CISA KEV, GitHub Security Advisories, NVD, OSV.dev | tl;dr sec, Krebs on Security, Risky Business | affected repo advisories, patched release notes, incident postmortems |
| **E** Repos | Best of JS, Socket Trending, GitHub Trending | LibHunt, npm trends, PyPI Stats | `githubSearchRepositories`, releases, merged PRs, changelogs |

---

## A — AI

Model labs, API/platform changes, research, and open-model momentum.

### Primary

| Source | URL | Why it matters |
|--------|-----|----------------|
| OpenAI Blog | https://openai.com/blog | Model launches, pricing, product changes |
| OpenAI Changelog | https://platform.openai.com/docs/changelog | API-level changes and deprecations |
| Anthropic News | https://www.anthropic.com/news | Claude model/platform updates |
| Google AI Blog | https://blog.google/technology/ai/ | Gemini and DeepMind launches |
| Hugging Face Blog | https://huggingface.co/blog | Open models, datasets, tooling |
| Meta AI Blog | https://ai.meta.com/blog/ | Llama and research releases |
| Mistral News | https://mistral.ai/news/ | Model and platform updates |
| DeepSeek News | https://api-docs.deepseek.com/news | Model and API updates |
| xAI Blog | https://x.ai/blog | Grok launches and capabilities |
| Cohere Blog | https://cohere.com/blog | Enterprise model changes |
| Stability AI News | https://stability.ai/news | Image/video/audio model releases |
| NVIDIA AI Blog | https://blogs.nvidia.com/blog/category/deep-learning/ | Inference, GPUs, AI infra launches |

### Secondary

| Source | URL | Role |
|--------|-----|------|
| AINews (smol.ai) | https://news.smol.ai | High-signal roundup |
| Latent.Space | https://www.latent.space | Strong commentary and synthesis |
| HF Daily Papers | https://huggingface.co/papers | Research signal |
| Simon Willison's Blog | https://simonwillison.net | API/model usage changes and practical impact |
| The Batch | https://www.deeplearning.ai/the-batch/ | Curated research/product recap |
| Interconnects | https://www.interconnects.ai | Research and model context |
| Ahead of AI | https://magazine.sebastianraschka.com | Research synthesis |
| Import AI | https://importai.substack.com | Market and research context |
| TheSequence | https://thesequence.substack.com | Curated AI ecosystem digest |
| TLDR AI | https://tldr.tech/ai | Discovery-only recap |
| OpenRouter Rankings | https://openrouter.ai/rankings | Usage and pricing deltas |
| Artificial Analysis | https://artificialanalysis.ai/leaderboards | Benchmark context |
| LMSYS Chatbot Arena | https://chat.lmsys.org/?leaderboard | Relative model quality signal |
| Papers With Code | https://paperswithcode.com | SOTA and benchmark tracking |
| arXiv cs.AI / cs.CL | https://arxiv.org/list/cs.AI/recent | Raw paper flow |

### Validation

| Source | URL / Repo | Use |
|--------|------------|-----|
| `huggingface/transformers` | GitHub repo | Model support landed? |
| `vllm-project/vllm` | GitHub repo | Inference/runtime changes |
| `ollama/ollama` | GitHub repo | Local model packaging and releases |
| `ggerganov/llama.cpp` | GitHub repo | Open-model runtime momentum |
| `openai/openai-python` | GitHub repo | SDK/API proof |
| `anthropics/anthropic-sdk-python` | GitHub repo | SDK/API proof |
| `modelcontextprotocol/servers` | GitHub repo | Agent ecosystem signal |
| `microsoft/autogen` | GitHub repo | Agent framework momentum |
| `crewAIInc/crewAI` | GitHub repo | Agent framework releases |
| `run-llama/llama_index` | GitHub repo | Retrieval/agent releases |
| `langchain-ai/langchain` | GitHub repo | Ecosystem shifts and releases |
| `open-webui/open-webui` | GitHub repo | Open tooling momentum |
| `deepseek-ai/DeepSeek-V3` | GitHub repo | Open-model release proof |
| `openai/tiktoken` | GitHub repo | Tokenizer/API support changes |

### Optional

Ben's Bites, AI Engineer, The Rundown AI, The AI Optimist, The Neuron, Turing Post, Techpresso, AI For Developers, BuzzRobot, 7min.ai, LLMs Research, Data Elixir, Marketing AI Institute, Not A Bot, AI Breakfast, FutureTools Weekly, Lenny's Newsletter, Visually AI, Almost Timely, 100 school, There's An AI For That.

Community discovery only: r/LocalLLaMA, r/MachineLearning, vendor X accounts.

---

## B — Devtools

Runtimes, cloud platforms, build tools, package managers, and infra changelogs.

### Primary

| Source | URL | Why it matters |
|--------|-----|----------------|
| Vercel Changelog | https://vercel.com/changelog | Next.js and platform changes |
| Cloudflare Blog | https://blog.cloudflare.com | Workers, R2, D1, platform updates |
| Node.js Blog | https://nodejs.org/en/blog | Releases and security updates |
| Bun Blog | https://bun.sh/blog | Runtime releases and perf claims |
| Deno Blog | https://deno.com/blog | Runtime and Deploy updates |
| TypeScript Blog | https://devblogs.microsoft.com/typescript/ | TS releases and compiler changes |
| Kubernetes Releases | https://kubernetes.io/releases/ | Major orchestrator version changes |
| Docker Blog | https://www.docker.com/blog/ | Engine/Desktop/Hub changes |
| GitHub Changelog | https://github.blog/changelog/ | Actions, API, Copilot, repo platform changes |
| Rust Blog | https://blog.rust-lang.org/ | Language/tooling shifts |
| Go Blog | https://go.dev/blog | Language/tooling shifts |
| AWS What's New | https://aws.amazon.com/new/ | Platform launches and pricing changes |
| Azure Updates | https://azure.microsoft.com/en-us/updates/ | Platform launches and changes |
| Google Cloud Blog | https://cloud.google.com/blog | Cloud platform and AI infra |

### Secondary

| Source | URL | Role |
|--------|-----|------|
| TLDR DevOps | https://tldr.tech/devops | Discovery signal |
| InfoQ | https://www.infoq.com | Curated engineering coverage |
| The New Stack | https://thenewstack.io | Infra/devtools context |
| Node Weekly | https://nodeweekly.com | Node-specific recap |
| Golang Weekly | https://golangweekly.com | Go-specific recap |

### Validation

| Source | URL / Repo | Use |
|--------|------------|-----|
| `oven-sh/bun` | GitHub repo | Runtime proof and star velocity |
| `denoland/deno` | GitHub repo | Runtime proof |
| `nodejs/node` | GitHub repo | Release/security verification |
| `microsoft/TypeScript` | GitHub repo | Language release verification |
| `pnpm/pnpm` | GitHub releases | Package manager verification |
| `biomejs/biome` | GitHub releases | Linter/formatter changes |
| `vercel/turborepo` | GitHub releases | Monorepo tooling changes |
| `evanw/esbuild` | GitHub releases | Bundler changes |
| `docker/cli` | GitHub repo | Tooling proof |
| `kubernetes/kubernetes` | GitHub repo | Release verification |
| `rust-lang/rust` | GitHub repo | Toolchain proof |

### Optional

Vendor release pages and changelogs for niche tools surfaced during discovery.

---

## C — Web Platform

Browser APIs, JavaScript language proposals, CSS/platform features, and cross-browser shipping status. Treat framework-specific sources as optional unless the user explicitly asks for them or discovery makes them clearly relevant.

### Primary

| Source | URL | Why it matters |
|--------|-----|----------------|
| Chrome Developers Blog | https://developer.chrome.com/blog | Browser releases, DevTools, API launches, perf guidance (includes web.dev) |
| WebKit Blog | https://webkit.org/blog/ | Safari and WebKit changes |
| MDN Blog | https://developer.mozilla.org/en-US/blog/ | Standards and compat guidance |
| Mozilla Hacks | https://hacks.mozilla.org/ | Firefox and platform engineering |
| TC39 Proposals | https://github.com/tc39/proposals | ECMAScript stage movement |
| Chrome Platform Status | https://chromestatus.com/features | Shipping status confirmation |
| Baseline / web-platform-dx | https://github.com/web-platform-dx/web-features | Browser support confirmation |

### Secondary

| Source | URL | Role |
|--------|-----|------|
| JavaScript Weekly | https://javascriptweekly.com | Ecosystem scan |
| Frontend Focus | https://frontendfoc.us | Frontend scan |
| Bytes.dev | https://bytes.dev | Digest and discovery |
| CSS Weekly | https://css-weekly.com | CSS-specific changes |
| Smashing Magazine Newsletter | https://www.smashingmagazine.com/the-smashing-newsletter/ | Broader frontend context |
| State of JS / HTML / CSS | https://stateofjs.com | Ecosystem trend context, not breaking-news proof |

### Validation

| Source | URL / Repo | Use |
|--------|------------|-----|
| `tc39/proposals` | GitHub repo | Stage movement proof |
| `whatwg/html` | GitHub repo | Spec activity signal |
| `w3c/csswg-drafts` | GitHub repo | CSS feature movement |
| `mdn/content` | GitHub repo | Documentation/compat proof |
| `mdn/browser-compat-data` | GitHub repo | Browser support proof |
| `web-platform-dx/web-features` | GitHub repo | Baseline confirmation |
| Chrome Platform Status | https://chromestatus.com/features | Shipping confirmation |

### Optional

Framework-specific sources only when directly relevant: React Blog, Vue Blog, Svelte Blog, Angular Blog, This Week In React, `facebook/react`, `vercel/next.js`, `vitejs/vite`, `vuejs/core`, `sveltejs/svelte`, `nuxt/nuxt`, `angular/angular`, `tailwindlabs/tailwindcss`, `honojs/hono`.

---

## D — Security

Vulnerability databases, incident reporting, exploit activity, and supply-chain monitoring.

### Primary

| Source | URL | Why it matters |
|--------|-----|----------------|
| CISA KEV | https://www.cisa.gov/known-exploited-vulnerabilities-catalog | Active exploitation signal |
| GitHub Security Advisories | https://github.com/advisories | Package and repo advisories |
| NVD | https://nvd.nist.gov/ | CVE source of record |
| OSV.dev | https://osv.dev/ | Open source vuln database |
| OpenCVE | https://opencve.io/ | Filterable CVE workflow |
| Google Project Zero | https://googleprojectzero.blogspot.com/ | High-impact research |
| Microsoft Security Response | https://msrc.microsoft.com/blog | Microsoft advisories |
| Snyk Advisories | https://security.snyk.io/ | Package-focused advisory follow-up |
| Cloudflare Security | https://blog.cloudflare.com/tag/security/ | Incidents and platform defense |

### Secondary

| Source | URL | Role |
|--------|-----|------|
| tl;dr sec | https://tldrsec.com | Strong curated digest |
| Krebs on Security | https://krebsonsecurity.com | Incident context |
| Risky Business | https://risky.biz/ | Industry recap |
| BleepingComputer | https://www.bleepingcomputer.com | Incident discovery |
| The Hacker News | https://thehackernews.com | Discovery only, verify before using |
| TLDR InfoSec | https://tldr.tech/infosec | Discovery signal |
| Wiz Research | https://www.wiz.io/blog | Cloud-security context |
| Socket.dev Blog | https://socket.dev/blog | Package-ecosystem context |
| Phylum Blog | https://blog.phylum.io/ | Supply-chain research |

### Validation

| Source | URL / Repo | Use |
|--------|------------|-----|
| Affected project `GHSA-*` page | GitHub advisory | Canonical package/repo impact |
| Patched release notes | vendor/repo release notes | Fixed versions |
| Incident postmortem | vendor blog/status page | Root cause and mitigation |
| `githubSearchCode` | repo code | Confirm vulnerable package / fix landed |
| `githubViewRepoStructure` | repo structure | Find changelog, advisory docs |

### Optional

Vendor trust centers, CERT advisories, and language/package-specific feeds for surfaced issues.

---

## E — Repos & Releases

Trending repositories, star velocity, changelogs, and release notes across categories.

### Primary

| Source | URL | Why it matters |
|--------|-----|----------------|
| Best of JS | https://bestofjs.org | Strong JS/TS signal |
| Socket Trending | https://socket.dev/npm/category/trending | npm momentum plus risk context |
| GitHub Trending | https://github.com/trending | Fresh repo momentum (use after non-GitHub trend checks) |
| GitHub Blog | https://github.blog | Product and ecosystem signals |
| GitHub Explore | https://github.com/explore | Curated ecosystem entry points |

### Secondary

| Source | URL | Role |
|--------|-----|------|
| LibHunt | https://www.libhunt.com | Trend discovery |
| npm trends | https://npmtrends.com | Package adoption comparison |
| PyPI Stats | https://pypistats.org | Python package adoption comparison |
| Star History | https://star-history.com | Growth-shape validation |

### Validation

| Source | URL / Repo | Use |
|--------|------------|-----|
| `githubSearchRepositories` | Octocode | Find candidates by stars/topic/push date |
| `githubViewRepoStructure` | Octocode | Find changelog/release docs |
| `githubGetFileContent` | Octocode | Read release notes and changelogs |
| `githubSearchCode` | Octocode | Validate specific deprecations or APIs |
| merged PRs | repo PR history | Prove shipped work, not hype alone |

High-value repo categories: AI tooling, TS/JS tooling, build tools, browser frameworks, infra/observability, security tools, DB tools, and CLI tools.

### Optional

Language-specific trending sites surfaced during discovery.

---

## Cross-Domain Discovery

Use these only for the initial scan and for catching cross-domain signals. They do not replace domain-primary verification.

| Source | URL | Notes |
|--------|-----|-------|
| Reuters Technology | https://www.reuters.com/technology/ | Top-tier business/industry reporting; broad tech signal, often earliest on company and policy moves |
| CNBC Technology | https://www.cnbc.com/technology/ | Broad market + product + startup coverage; good for public-company and policy signal |
| TechCrunch | https://techcrunch.com/ | Strong startup, funding, product, and AI/devtools discovery |
| WIRED | https://www.wired.com/ | Strong long-form technology, AI, security, and culture coverage |
| The Verge | https://www.theverge.com/ | Strong consumer tech, platform, policy, and product coverage |
| Ars Technica | https://arstechnica.com | Strong engineering-oriented tech reporting |
| Engadget | https://www.engadget.com | Broad product/platform discovery |
| MIT Technology Review | https://www.technologyreview.com | Strong AI/science/industry trend coverage |
| VentureBeat | https://venturebeat.com | Strong AI, enterprise, and startup coverage |
| Hacker News | https://news.ycombinator.com | Best single cross-domain discovery source |
| Hacker Newsletter | https://hackernewsletter.com | Curated HN recap |
| TLDR Tech | https://tldr.tech | Broad, fast scan |
| Changelog News | https://changelog.com/news | Strong for devtools/web/repos |
| TechURLs | https://www.techurls.com | Broad discovery |
| Lobsters | https://lobste.rs | Good for B/C/D |
| daily.dev | https://daily.dev | Discovery only, may be unreachable |
| Google Trends | https://trends.google.com/trending | Weak signal, use cautiously |
| Exploding Topics | https://explodingtopics.com | Emerging themes, not proof |
| Product Hunt | https://www.producthunt.com | Product discovery only |

---

## RSS Feeds

Single block for feed readers and automation.

```text
# Top-tier tech news
https://techcrunch.com/feed/
https://www.wired.com/feed/rss
https://www.theverge.com/rss/index.xml
https://feeds.arstechnica.com/arstechnica/index
https://www.engadget.com/rss.xml
https://www.technologyreview.com/feed/
https://venturebeat.com/feed

# AI
https://openai.com/blog/rss.xml
https://www.anthropic.com/rss.xml
https://simonwillison.net/atom/everything/
https://www.latent.space/feed
https://www.bensbites.com/feed
https://huggingface.co/papers/rss
https://arxiv.org/rss/cs.AI
https://www.interconnects.ai/feed
https://magazine.sebastianraschka.com/feed

# Devtools
https://changelog.com/news/feed
https://blog.cloudflare.com/rss/
https://kubernetes.io/feed.xml
https://nodejs.org/en/feed/blog.xml
https://bun.sh/rss.xml
https://github.com/biomejs/biome/releases.atom
https://github.com/evanw/esbuild/releases.atom
https://github.com/vercel/turborepo/releases.atom

# Web
https://developer.chrome.com/blog/feed.xml
https://web.dev/feed.xml
https://webkit.org/feed/
https://hacks.mozilla.org/feed/
https://javascriptweekly.com/rss/
https://frontendfoc.us/rss/
https://github.com/honojs/hono/releases.atom

# Security
https://www.cisa.gov/cybersecurity-advisories/all.xml
https://googleprojectzero.blogspot.com/feeds/posts/default
https://krebsonsecurity.com/feed/
https://feeds.feedburner.com/TheHackersNews
https://www.bleepingcomputer.com/feed/
https://snyk.io/blog/feed/
https://blog.phylum.io/rss/

# Web-only during last validation on 2026-04-01 (no confirmed official public RSS found)
# https://www.reuters.com/technology/
# https://www.cnbc.com/technology/
```

---

## Awesome Lists

Community-maintained discovery sources for expanding the catalog later. Not part of the default execution path.

| Repo | Coverage |
|------|----------|
| `kilimchoi/engineering-blogs` | Engineering blog directory + OPML |
| `zudochkin/awesome-newsletters` | Newsletter master list |
| `plenaryapp/awesome-rss-feeds` | RSS/OPML collections |
| `vitalets/github-trending-repos` | Trending repo notifications |
| `TalEliyahu/awesome-security-newsletters` | Security newsletters |
| `alternbits/awesome-ai-newsletters` | AI newsletters |
| `vishalshar/awesome_ML_AI_RSS_feed` | ML/AI RSS feeds |
| `duanyytop/agents-radar` | AI agent ecosystem tracker |
