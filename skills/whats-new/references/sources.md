# Source Catalog

**Default:** `deep` mode. Use Octocode GitHub tools, not web browsing.

## Execution Protocol

1. **User overrides** → apply first
2. **Cross-domain discovery** → scan early, expand continuously
3. **Domain Primary** → check in order
4. **Domain Secondary** → corroborate
5. **Validation** → prove shipped code/releases
6. **Optional** → when primary exhausted or new signals emerge

**Evidence:** 1 primary + 1 validation per item. Cite explicitly in report.

**Web-content rule (all resources):** For every kept website/RSS item, open the canonical article URL and read full page content before summarizing. RSS snippets are discovery-only.

**Expansion:** Catalog is baseline, not ceiling. Use any relevant source (GitHub, vendor changelogs, trending). Framework/niche sources allowed when trending or repeatedly surfaced.

**Comprehensive:** Cross-domain → all Primary → all Secondary → all Validation → Optional. Log all sources checked.

---

## A — AI

Model labs, API/platform changes, research, and open-model momentum.

### Websites

| Source | URL | Why it matters |
|--------|-----|----------------|
| OpenAI Blog | https://openai.com/blog | Model launches, pricing, product changes |
| OpenAI News | https://openai.com/news | Product launches, funding, research previews, and official company updates |
| OpenAI Changelog | https://platform.openai.com/docs/changelog | API-level changes and deprecations |
| Anthropic News | https://www.anthropic.com/news | Claude model/platform updates |
| Google AI Blog | https://blog.google/technology/ai/ | Gemini and DeepMind launches |
| Hugging Face Blog | https://huggingface.co/blog | Open models, datasets, tooling |
| The Decoder | https://the-decoder.com/ | Independent AI reporting with strong product and industry coverage |
| Meta AI Blog | https://ai.meta.com/blog/ | Llama and research releases |
| Mistral News | https://mistral.ai/news/ | Model and platform updates |
| DeepSeek News | https://api-docs.deepseek.com/news | Model and API updates |
| xAI Blog | https://x.ai/blog | Grok launches and capabilities |
| Stability AI News | https://stability.ai/news | Image/video/audio model releases |
| NVIDIA AI Blog | https://blogs.nvidia.com/blog/category/deep-learning/ | Inference, GPUs, AI infra launches |
| AINews (smol.ai) | https://news.smol.ai | High-signal roundup |
| The Batch | https://www.deeplearning.ai/the-batch/ | Curated research/product recap |
| arXiv cs.AI | https://arxiv.org/list/cs.AI/recent | Raw paper flow |
| arXiv cs.CL | https://arxiv.org/list/cs.CL/recent | NLP/LLM papers |

### Repos (Validation)

`huggingface/transformers`, `vllm-project/vllm`, `ollama/ollama`, `ggerganov/llama.cpp`, `openai/openai-python`, `anthropics/anthropic-sdk-python`, `modelcontextprotocol/servers`, `microsoft/autogen`, `crewAIInc/crewAI`, `run-llama/llama_index`, `langchain-ai/langchain`, `open-webui/open-webui`, `deepseek-ai/DeepSeek-V3`, `openai/tiktoken`

### RSS Feeds (verified 2026-04-01)

```
https://openai.com/blog/rss.xml
https://openai.com/news/rss.xml
https://blog.google/technology/ai/rss
https://huggingface.co/blog/feed.xml
https://blogs.nvidia.com/blog/category/deep-learning/feed/
https://simonwillison.net/atom/everything/
https://www.latent.space/feed
https://www.bensbites.com/feed
https://news.smol.ai/rss.xml
https://www.interconnects.ai/feed
https://magazine.sebastianraschka.com/feed
https://importai.substack.com/feed
https://thesequence.substack.com/feed
https://the-decoder.com/feed/
https://arxiv.org/rss/cs.AI
https://arxiv.org/rss/cs.CL
```

**Note:** Anthropic, Hugging Face Papers, Meta AI, Mistral, DeepSeek, xAI, Cohere, Stability AI, TLDR AI do not provide public RSS feeds.

### Custom Resources

- **Optional aggregators:** Ben's Bites, AI Engineer, The Rundown AI, The Neuron, Turing Post, Techpresso
- **Community discovery:** r/LocalLLaMA, r/MachineLearning (use cautiously, verify via primary sources)

---

## B — Devtools

Runtimes, cloud platforms, build tools, package managers, and infra changelogs.

### Websites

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
| GitHub Changelog | https://github.blog/changelog/ | Actions, API, Copilot, platform changes |
| Cursor Changelog | https://cursor.com/changelog | Cursor agent, Composer, and enterprise/runtime changes |
| Rust Blog | https://blog.rust-lang.org/ | Language/tooling shifts |
| Go Blog | https://go.dev/blog | Language/tooling shifts |
| AWS What's New | https://aws.amazon.com/new/ | Platform launches and pricing changes |
| Google Cloud Blog | https://cloud.google.com/blog | Cloud platform and AI infra |
| TLDR DevOps | https://tldr.tech/devops | Discovery signal |
| InfoQ | https://www.infoq.com | Curated engineering coverage |
| The New Stack | https://thenewstack.io | Infra/devtools context |
| Node Weekly | https://nodeweekly.com | Node-specific recap |
| Golang Weekly | https://golangweekly.com | Go-specific recap |

### Repos (Validation)

`oven-sh/bun`, `denoland/deno`, `nodejs/node`, `microsoft/TypeScript`, `pnpm/pnpm`, `biomejs/biome`, `vercel/turborepo`, `evanw/esbuild`, `docker/cli`, `kubernetes/kubernetes`, `rust-lang/rust`

### RSS Feeds

```
https://changelog.com/news/feed
https://blog.cloudflare.com/rss/
https://kubernetes.io/feed.xml
https://nodejs.org/en/feed/blog.xml
https://bun.com/rss.xml
https://cursor.com/changelog/rss.xml
https://github.com/biomejs/biome/releases.atom
https://github.com/evanw/esbuild/releases.atom
https://github.com/vercel/turborepo/releases.atom
```

### Custom Resources

- Vendor release pages and changelogs for niche tools surfaced during discovery

---

## C — Web Platform

Browser APIs, JavaScript language proposals, CSS/platform features, and cross-browser shipping status.

### Websites

| Source | URL | Why it matters |
|--------|-----|----------------|
| Chrome Dev Blog | https://developer.chrome.com/blog | Browser releases, DevTools, API launches |
| web.dev | https://web.dev | Performance and best practices |
| WebKit Blog | https://webkit.org/blog/ | Safari and WebKit changes |
| MDN Blog | https://developer.mozilla.org/en-US/blog/ | Standards and compat guidance |
| Mozilla Hacks | https://hacks.mozilla.org/ | Firefox and platform engineering |
| TC39 Proposals | https://github.com/tc39/proposals | ECMAScript stage movement |
| Chrome Platform Status | https://chromestatus.com/features | Shipping status confirmation |
| Baseline | https://github.com/web-platform-dx/web-features | Browser support confirmation |
| JavaScript Weekly | https://javascriptweekly.com | Ecosystem scan |
| Frontend Focus | https://frontendfoc.us | Frontend scan |
| Bytes.dev | https://bytes.dev | Digest and discovery |
| CSS Weekly | https://css-weekly.com | CSS-specific changes |
| Smashing Magazine | https://www.smashingmagazine.com/the-smashing-newsletter/ | Frontend context |
| State of JS | https://stateofjs.com | Ecosystem trends (not breaking news) |

### Repos (Validation)

`tc39/proposals`, `whatwg/html`, `w3c/csswg-drafts`, `mdn/content`, `mdn/browser-compat-data`, `web-platform-dx/web-features`

### RSS Feeds

```
https://developer.chrome.com/blog/feed.xml
https://web.dev/feed.xml
https://webkit.org/feed/
https://hacks.mozilla.org/feed/
https://javascriptweekly.com/rss/
https://frontendfoc.us/rss/
https://github.com/honojs/hono/releases.atom
```

### Custom Resources

**Framework-specific (when trending):**
- React Blog, Vue Blog, Svelte Blog, Angular Blog, This Week In React
- Repos: `facebook/react`, `vercel/next.js`, `vitejs/vite`, `vuejs/core`, `sveltejs/svelte`, `nuxt/nuxt`, `angular/angular`, `tailwindlabs/tailwindcss`, `honojs/hono`

---

## D — Security

Vulnerability databases, incident reporting, exploit activity, and supply-chain monitoring.

### Websites

| Source | URL | Why it matters |
|--------|-----|----------------|
| CISA KEV | https://www.cisa.gov/known-exploited-vulnerabilities-catalog | Active exploitation signal |
| GitHub Advisories | https://github.com/advisories | Package and repo advisories |
| NVD | https://nvd.nist.gov/ | CVE source of record |
| OSV.dev | https://osv.dev/ | Open source vuln database |
| OpenCVE | https://opencve.io/ | Filterable CVE workflow |
| Google Project Zero | https://googleprojectzero.blogspot.com/ | High-impact research |
| Microsoft Security | https://msrc.microsoft.com/blog | Microsoft advisories |
| Snyk Advisories | https://security.snyk.io/ | Package-focused advisory follow-up |
| Cloudflare Security | https://blog.cloudflare.com/tag/security/ | Incidents and platform defense |
| tl;dr sec | https://tldrsec.com | Strong curated digest |
| Krebs on Security | https://krebsonsecurity.com | Incident context |
| Risky Business | https://risky.biz/ | Industry recap |
| BleepingComputer | https://www.bleepingcomputer.com | Incident discovery |
| The Hacker News | https://thehackernews.com | Discovery only (verify first) |
| TLDR InfoSec | https://tldr.tech/infosec | Discovery signal |
| Wiz Research | https://www.wiz.io/blog | Cloud-security context |
| Socket.dev Blog | https://socket.dev/blog | Package-ecosystem context |
| Veracode Blog (Phylum) | https://www.veracode.com/blog/ | Supply-chain research |

### Repos (Validation)

- Affected project GHSA pages (GitHub advisories)
- Patched release notes
- Incident postmortems
- Use `githubSearchCode` and `githubViewRepoStructure` to confirm vulnerable package / fix landed

### RSS Feeds

```
https://www.cisa.gov/cybersecurity-advisories/all.xml
https://googleprojectzero.blogspot.com/feeds/posts/default
https://krebsonsecurity.com/feed/
https://feeds.feedburner.com/TheHackersNews
https://www.bleepingcomputer.com/feed/
https://snyk.io/blog/feed/
https://www.veracode.com/blog/feed/
```

### Custom Resources

- Vendor trust centers
- CERT advisories
- Language/package-specific security feeds

---

## E — Repos & Releases

Trending repositories, star velocity, changelogs, and release notes across categories.

### Websites

| Source | URL | Why it matters |
|--------|-----|----------------|
| GitHub Trending | https://github.com/trending | Fresh repo momentum and category discovery |
| GitHub Explore | https://github.com/explore | Curated ecosystem entry points |
| GitHub Blog | https://github.blog | Product and ecosystem signals |
| Best of JS | https://bestofjs.org | Strong JS/TS signal |
| Socket Trending | https://socket.dev/npm/category/trending | npm momentum plus risk context |
| LibHunt | https://www.libhunt.com | Trend discovery |
| npm trends | https://npmtrends.com | Package adoption comparison |
| PyPI Stats | https://pypistats.org | Python package adoption comparison |
| Star History | https://star-history.com | Growth-shape validation |

### Repos (Validation)

Use Octocode tools:
- `githubSearchRepositories` — Find candidates by stars/topic/push date
- `githubViewRepoStructure` — Find changelog/release docs
- `githubGetFileContent` — Read release notes and changelogs
- `githubSearchCode` — Validate specific deprecations or APIs
- Check merged PRs — Prove shipped work, not hype alone

**High-value categories:** AI tooling, TS/JS tooling, build tools, browser frameworks, infra/observability, security tools, DB tools, CLI tools

### RSS Feeds

```
# GitHub repo releases (examples)
https://github.com/biomejs/biome/releases.atom
https://github.com/evanw/esbuild/releases.atom
https://github.com/vercel/turborepo/releases.atom
https://github.com/honojs/hono/releases.atom
```

**Pattern:** `https://github.com/{owner}/{repo}/releases.atom`

### Custom Resources

- Language-specific trending sites surfaced during discovery
- Topic-specific GitHub searches: `topics:["ai"]`, `topics:["typescript"]`, etc.

---

## Cross-Domain Discovery

Use these for initial scan and catching cross-domain signals. They do not replace domain-primary verification.

### Tier 1 (scan early)

| Source | URL | Notes |
|--------|-----|-------|
| Hacker News | https://news.ycombinator.com | Best single cross-domain discovery source |
| Techmeme | https://www.techmeme.com/ | Best pure tech-news aggregator for executive and product momentum scans |
| TechCrunch | https://techcrunch.com/ | Strong startup, funding, product, AI/devtools discovery |
| Reuters Tech | https://www.reuters.com/technology/ | Top-tier business/industry reporting |
| CNBC Tech | https://www.cnbc.com/technology/ | Broad market + product + startup coverage |
| WIRED | https://www.wired.com/ | Strong long-form tech, AI, security coverage |
| The Verge | https://www.theverge.com/ | Strong consumer tech, platform, policy coverage |
| Ars Technica | https://arstechnica.com | Strong engineering-oriented tech reporting |

### Tier 2 (broad scan)

| Source | URL | Role |
|--------|-----|------|
| MIT Tech Review | https://www.technologyreview.com | Strong AI/science/industry trends |
| VentureBeat | https://venturebeat.com | Strong AI, enterprise, startup coverage |
| Yahoo Tech | https://tech.yahoo.com/news/ | Broad tech discovery and syndication surface; useful for scan breadth, not as a primary source |
| Yahoo Finance News | https://finance.yahoo.com/news/ | Strong business/market pulse around AI funding, public companies, and industry context; discovery only |
| TLDR Tech | https://tldr.tech | Broad, fast scan |
| Changelog News | https://changelog.com/news | Strong for devtools/web/repos |
| Hacker Newsletter | https://hackernewsletter.com | Curated HN recap |
| Lobsters | https://lobste.rs | Good for devtools/web/security |

### Tier 3 (supplemental)

TechURLs, Engadget, daily.dev, Product Hunt, Exploding Topics, Google Trends (weak signal, use cautiously)

### RSS Feeds (Cross-Domain)

```
https://techcrunch.com/feed/
https://www.techmeme.com/feed.xml
https://www.wired.com/feed/rss
https://www.theverge.com/rss/index.xml
https://feeds.arstechnica.com/arstechnica/index
https://www.engadget.com/rss.xml
https://www.technologyreview.com/feed/
https://venturebeat.com/feed
```

---

## Awesome Lists (Catalog Expansion)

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
