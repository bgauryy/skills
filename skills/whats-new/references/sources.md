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

### Official Sources

| Source | URL | Rating | Why it matters |
|--------|-----|--------|----------------|
| OpenAI Blog | https://openai.com/blog | 10/10 | Model launches, pricing, product changes |
| OpenAI News | https://openai.com/news | 9.5/10 | Product launches, funding, research previews, and official company updates |
| OpenAI Changelog | https://platform.openai.com/docs/changelog | 10/10 | API-level changes and deprecations |
| Anthropic News | https://www.anthropic.com/news | 9/10 | Claude model/platform updates |
| Google AI Blog | https://blog.google/technology/ai/ | 9/10 | Gemini and DeepMind launches |
| Google DeepMind Blog | https://deepmind.google/discover/blog/ | 9/10 | Frontier model, research, and product launches |
| Gemini API Changelog | https://ai.google.dev/gemini-api/docs/changelog | 9.5/10 | Gemini API changes, deprecations, and SDK updates |
| Hugging Face Blog | https://huggingface.co/blog | 9/10 | Open models, datasets, tooling |
| Meta AI Blog | https://ai.meta.com/blog/ | 8/10 | Llama and research releases |
| Mistral News | https://mistral.ai/news/ | 8.5/10 | Model and platform updates |
| DeepSeek News | https://api-docs.deepseek.com/news | 8.5/10 | Model and API updates |
| xAI Blog | https://x.ai/blog | 7.5/10 | Grok launches and capabilities |
| Together AI Blog | https://www.together.ai/blog | 8/10 | Open-model serving, inference, and API launches |
| Fireworks AI Blog | https://fireworks.ai/blog | 7.5/10 | Inference platform and model-serving updates |
| Replicate Blog | https://replicate.com/blog | 8/10 | Open-model deployment and tooling launches |
| ElevenLabs Blog | https://elevenlabs.io/blog | 8/10 | Voice model and API product launches |
| Runway Research | https://runwayml.com/research/ | 8/10 | Generative video model and research releases |
| Allen AI Blog | https://allenai.org/blog | 8/10 | Research, open models, and evaluation work |
| Cerebras Blog | https://www.cerebras.ai/blog | 8/10 | AI hardware and inference stack launches |
| Sakana AI Blog | https://sakana.ai/blog/ | 8/10 | Frontier research and product updates |
| Qwen Blog | https://qwenlm.github.io/blog/ | 8.5/10 | Alibaba Qwen model and agent launches |
| Stability AI News | https://stability.ai/news | 7.5/10 | Image/video/audio model releases |
| NVIDIA AI Blog | https://blogs.nvidia.com/blog/category/deep-learning/ | 8/10 | Inference, GPUs, AI infra launches |

### News (Primary Reporting)

| Source | URL | Rating | Why it matters | Role |
|--------|-----|--------|----------------|------|
| Reuters AI | https://www.reuters.com/technology/artificial-intelligence/ | 9.5/10 | Wire-level business, regulation, and enterprise AI reporting | Keep primary |
| TechCrunch AI | https://techcrunch.com/category/artificial-intelligence/ | 9/10 | High-volume startup, launch, and product coverage with a working AI category RSS feed | Keep primary |
| The Decoder | https://the-decoder.com/ | 8.5/10 | Independent AI reporting with strong product and industry coverage | Keep primary |
| IEEE Spectrum AI | https://spectrum.ieee.org/topic/artificial-intelligence/ | 8.5/10 | Broad engineering and industry AI reporting from a strong editorial source | Keep primary |
| Artificial Intelligence News | https://www.artificialintelligence-news.com/ | 8/10 | Dedicated AI news outlet with a working public RSS feed | Keep primary |
| The Information | https://www.theinformation.com/ | 8.5/10 | High-signal enterprise AI reporting; expect paywalls on many stories | Keep primary when accessible |

### Newsletters & Roundups

| Source | URL | Rating | Why it matters | Role |
|--------|-----|--------|----------------|------|
| Superhuman AI | https://www.superhuman.ai/ | 7.5/10 | Fast daily AI roundup with broad launch coverage, but challenge-protected here | Keep secondary |
| The Rundown AI | https://www.therundown.ai/ | 7.5/10 | Fast daily AI roundup with strong breadth, but challenge-protected here | Keep secondary |
| AINews (smol.ai) | https://news.smol.ai | 8/10 | High-signal roundup with strong community discovery value | Keep secondary |
| The Batch | https://www.deeplearning.ai/the-batch/ | 8/10 | Curated research and product recap with better filtering than most newsletters | Keep secondary |
| TLDR AI | https://tldr.tech/ai | 7/10 | Broad discovery signal and launch coverage, but overlaps other roundup sources | Keep tertiary |

### Vertical Industry Watch

| Source | URL | Rating | Why it matters | Role |
|--------|-----|--------|----------------|------|
| Accounting Today AI | https://www.accountingtoday.com/artificial-intelligence | 6.5/10 | Niche AI adoption and workflow coverage in accounting and finance with an AI-specific RSS feed | Keep tertiary |

### Research & Papers

| Source | URL | Rating | Why it matters |
|--------|-----|--------|----------------|
| arXiv cs.AI | https://arxiv.org/list/cs.AI/recent | 8.5/10 | Raw paper flow |
| arXiv cs.CL | https://arxiv.org/list/cs.CL/recent | 8/10 | NLP/LLM papers |

### Trend Surfaces

| Source | URL | Rating | Why it matters |
|--------|-----|--------|----------------|
| Hugging Face Trending Models | https://huggingface.co/models?sort=trending | 9/10 | Fast signal for open-model momentum |
| Hugging Face Trending Datasets | https://huggingface.co/datasets?sort=trending | 8/10 | Dataset launches and evaluation momentum |
| Hugging Face Trending Papers | https://huggingface.co/papers/trending | 8/10 | Research papers with strong current attention |
| Hugging Face Trending Spaces | https://huggingface.co/spaces?sort=trending | 7.5/10 | Demo/app momentum and multimodal experiments |
| GitHub Trending Daily | https://github.com/trending?since=daily | 9.5/10 | Must-scan daily breakout repos across categories |
| GitHub Trending Python (Daily) | https://github.com/trending/python?since=daily | 9/10 | Daily Python breakout repos, including many model and agent projects |
| GitHub Trending TypeScript (Daily) | https://github.com/trending/typescript?since=daily | 9/10 | Daily TypeScript breakout repos, especially coding agents and app shells |
| GitHub AI Topic | https://github.com/topics/artificial-intelligence | 7.5/10 | High-level repo discovery and momentum |
| Papers with Code Latest | https://paperswithcode.com/latest | 8/10 | Paper and implementation discovery |
| Artificial Analysis | https://artificialanalysis.ai/ | 8.5/10 | Benchmark and model-comparison signal |
| LMArena | https://lmarena.ai/ | 8/10 | Public preference signal for model quality |

### Repos (Validation)

`google-gemini/gemini-cli`, `openai/codex`, `openclaw/openclaw`

`huggingface/transformers`, `huggingface/datasets`, `huggingface/text-generation-inference`, `huggingface/text-embeddings-inference`, `vllm-project/vllm`, `sgl-project/sglang`, `ollama/ollama`, `ggml-org/llama.cpp`, `NVIDIA/TensorRT-LLM`, `BerriAI/litellm`

`openai/openai-python`, `openai/openai-node`, `openai/tiktoken`, `anthropics/anthropic-sdk-python`, `anthropics/anthropic-sdk-typescript`, `googleapis/python-genai`, `mistralai/client-python`, `cohere-ai/cohere-python`, `deepseek-ai/DeepSeek-V3`, `QwenLM/Qwen`, `QwenLM/Qwen-Agent`, `QwenLM/Qwen-Image`

`modelcontextprotocol/servers`, `microsoft/autogen`, `crewAIInc/crewAI`, `run-llama/llama_index`, `langchain-ai/langchain`, `open-webui/open-webui`, `Comfy-Org/ComfyUI`, `AUTOMATIC1111/stable-diffusion-webui`

### RSS Feeds (verified 2026-04-03)

```
https://openai.com/blog/rss.xml
https://openai.com/news/rss.xml
https://blog.google/technology/ai/rss
https://huggingface.co/blog/feed.xml
https://blogs.nvidia.com/blog/category/deep-learning/feed/
https://www.together.ai/blog/rss.xml
https://www.artificialintelligence-news.com/feed/
https://techcrunch.com/category/artificial-intelligence/feed/
https://www.accountingtoday.com/artificial-intelligence.rss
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

**Note:** No stable public RSS feed found in this check for Anthropic, DeepMind, Meta AI, Mistral, DeepSeek, xAI, Cohere, Fireworks AI, Replicate, ElevenLabs, Allen AI, Cerebras, Sakana AI, Qwen, Stability AI, Reuters AI, Superhuman AI, The Rundown AI, The Neuron, or Turing Post.

### Custom Resources

- **Optional aggregators:** Ben's Bites, AI Engineer, The Neuron, Turing Post, Techpresso
- **Premium or challenge-protected news:** The AI Report Newsletter, AI Magazine, Superhuman AI, The Rundown AI, Reuters AI
- **Trend dashboards:** Hugging Face trending pages, Artificial Analysis, LMArena, Papers with Code Latest
- **Community discovery:** r/LocalLLaMA, r/MachineLearning, Hacker News AI threads (use cautiously, verify via primary sources)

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
