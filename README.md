# SEO Skills by Gaznil

**81 SEO and content skills for Claude — a complete, de-duplicated SEO library.**

Everything from technical audits and schema to AI search (GEO / AEO / LLMO), ecommerce SEO, international SEO, backlinks, local maps, Search Console and the full blog content pipeline. Built for Claude Code, Claude Desktop, and any agent that reads Agent Skills.

Assembled from five MIT-licensed sources, then filtered so **no two skills do the same job**, no names collide, and every internal `see also` reference resolves to a skill that actually exists.

---

## Install

**Claude Code plugin**

```bash
/plugin marketplace add gaznilmuzammil12-prog/seo-skills-by-gaznil
/plugin install seo-skills-by-gaznil
```

**Skills CLI**

```bash
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil
```

**One skill only**

```bash
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil@ai-seo
```

**Manual**

```bash
git clone https://github.com/gaznilmuzammil12-prog/seo-skills-by-gaznil.git
cp -r seo-skills-by-gaznil/skills/* ~/.claude/skills/
```

---

## The 81 skills

### AI search & answer engines

| Skill | What it does |
|---|---|
| `ai-seo` | When the user wants to optimize content for AI search engines, get cited by LLMs, or appear in AI-generated answers |
| `blog-geo` | AI citation readiness audit ONLY (does not touch Google rankings, use   blog-rewrite for combined Google+AI work) |
| `serp-features` | When the user wants to understand or optimize for SERP feature types (PAA, sitelinks, rich results, AI Overviews) |
| `featured-snippet` | When the user wants to optimize for Featured Snippets, Position Zero, or snippet extraction |
| `entity-seo` | When the user wants to optimize for entity recognition, Knowledge Graph, or entity-based SEO |

### Strategy & research

| Skill | What it does |
|---|---|
| `seo-strategy` | When the user wants to plan SEO strategy, prioritize SEO work, or understand the SEO workflow |
| `seo-audit` | When the user wants to audit, review, or diagnose SEO issues on their site |
| `keyword-research` | When the user wants to research keywords, find target keywords, or analyze search intent |
| `content-strategy` | When the user wants to plan a content strategy, decide what content to create, or figure out what topics to cover |
| `competitors` | When the user wants to create competitor comparison or alternative pages for SEO and sales enablement |
| `site-architecture` | When the user wants to plan, map, or restructure their website's page hierarchy, navigation, URL structure, or internal linking |
| `programmatic-seo` | When the user wants to create SEO-driven pages at scale using templates and data |
| `seo-cluster` | SERP-based semantic topic clustering for content architecture planning |
| `blog-strategy` | Blog strategy development including topic cluster architecture with   hub-and-spoke design, audience mapping, competitive landscape analysis,   AI cit |
| `blog-taxonomy` | Extract, suggest, and sync tags and categories for blog posts across all major   CMS platforms |
| `blog-cluster` | Semantic topic cluster planning and automated execution engine for claude-blog |
| `blog-calendar` | Generate editorial calendars for blogs with topic clusters, publishing   schedules, content decay detection, freshness update plans, seasonal   opport |

### On-page

| Skill | What it does |
|---|---|
| `title-tag` | When the user wants to optimize the title tag, page title, or SERP title |
| `meta-description` | When the user wants to optimize the meta description or meta tag description |
| `heading-structure` | When the user wants to optimize heading structure (H1-H6), fix heading hierarchy, or improve content structure |
| `page-metadata` | When the user wants to optimize meta tags other than title, description, Open Graph, or Twitter Cards |
| `open-graph` | When the user wants to add or optimize Open Graph metadata for social sharing |
| `twitter-cards` | When the user wants to add or optimize Twitter Card metadata for X (Twitter) link previews |
| `url-structure` | When the user wants to optimize URL structure, fix URL issues, or plan URL hierarchy |
| `canonical-tag` | When the user wants to configure canonical URLs, fix duplicate content, or consolidate URL signals |
| `internal-links` | When the user wants to optimize internal linking, fix orphan pages, or improve link structure |
| `content-optimization` | When the user wants to optimize content for SEO—word count, H2 keywords, keyword density, multimedia, tables, lists |
| `schema-markup` | When the user wants to add, fix, or optimize schema markup and structured data on their site |
| `eeat-signals` | When the user wants to improve E-E-A-T, add trust signals, or optimize for expertise and authority |

### Technical

| Skill | What it does |
|---|---|
| `site-crawlability` | When the user wants to improve crawlability, fix orphan pages, or optimize site structure for search engines |
| `indexing` | When the user wants to fix indexing issues from Search Console, use noindex, or implement Google Indexing API |
| `robots-txt` | When the user wants to configure, audit, or optimize robots.txt |
| `xml-sitemap` | When the user wants to create, audit, or optimize sitemap.xml |
| `core-web-vitals` | When the user wants to optimize Core Web Vitals, fix LCP, INP, or CLS issues |
| `mobile-friendly` | When the user wants to optimize for mobile-first indexing or fix mobile usability |
| `rendering-strategies` | When the user wants to choose or optimize rendering strategy for SEO |
| `indexnow` | When the user wants to implement IndexNow, notify search engines of new/updated URLs, or speed up Bing indexing |

### Ecommerce & local

| Skill | What it does |
|---|---|
| `seo-ecommerce` | E-commerce SEO analysis: Google Shopping visibility, Amazon marketplace   intelligence, product schema validation, competitor pricing analysis, and    |
| `local-seo` | When the user wants to optimize for local search, set up Google Business Profile, or build local citations |
| `seo-maps` | Maps intelligence for local SEO: geo-grid rank tracking, GBP profile   auditing via API, review intelligence across Google/Tripadvisor/Trustpilot,   c |

### International

| Skill | What it does |
|---|---|
| `seo-hreflang` | Hreflang and international SEO audit, validation, and generation |
| `blog-multilingual` | One-command multilingual blog creation |
| `blog-localize` | Cultural adaptation for translated content |
| `blog-translate` | Translate existing blog posts into one or more target languages with   SEO-optimized localization |
| `blog-locale-audit` | Audit a directory of multilingual blog content for completeness, consistency,   hreflang correctness, meta-tag parity, and freshness |

### Media & accessibility

| Skill | What it does |
|---|---|
| `seo-images` | Image optimization analysis for SEO and performance |
| `video-optimization` | When the user wants to optimize videos for Google Search, video sitemap, VideoObject schema, or video SEO on websites |
| `accessibility` | Audit and improve web accessibility following WCAG 2.2 guidelines |
| `blog-image` | AI image generation and editing for blog content powered by Gemini via MCP |
| `blog-chart` | Generate dark-mode-compatible inline SVG data visualization charts for blog   posts |
| `blog-audio` | Generate audio narration of blog posts using Google Gemini TTS |

### Off-page & authority

| Skill | What it does |
|---|---|
| `seo-backlinks` | Backlink profile analysis: referring domains, anchor text distribution, toxic link detection, competitor gap analysis |
| `public-relations` | When the user wants help with public relations, earned media, press coverage, journalist outreach, or media strategy (not pull requests) |
| `directory-submissions` | When the user wants to submit their product to startup, SaaS, AI, agent, MCP, no-code, or review directories for backlinks, domain rating, and discove |
| `parasite-seo` | When the user wants to choose or execute third-party platform SEO (high-authority sites for rankings or backlinks) |

### Content production

| Skill | What it does |
|---|---|
| `copywriting` | When the user wants to write, rewrite, or improve marketing copy for any page — including homepage, landing pages, pricing pages, feature pages, about |
| `seo-content-brief` | Generate competitive SEO content briefs with per-section word counts,   competitor scoring, keyword density guidance, and page-type templates |
| `blog` | Full-lifecycle blog engine with 30 sub-skills, 12 content templates, 5-category   100-point scoring, and 5 specialized agents |
| `blog-write` | Write new blog articles from scratch optimized for Google rankings and AI   citations |
| `blog-outline` | SERP-informed outline generation with H2/H3 heading hierarchy, competitive   content gap analysis, section-by-section word count targets, chart and im |
| `blog-brief` | Generate detailed content briefs for blog posts with target keywords,   content outlines, competitive analysis, recommended statistics, image and   ch |
| `blog-rewrite` | Rewrite and optimize existing blog posts for Google rankings (December 2025   Core Update, E-E-A-T) and AI citations (GEO/AEO) |
| `blog-repurpose` | Repurpose blog posts for social media, email, YouTube, Reddit, and LinkedIn |
| `blog-persona` | Create and manage writing personas with NNGroup 4-dimension tone framework   (Funny-Serious, Formal-Casual, Respectful-Irreverent, Enthusiastic-Matter |
| `blog-brand` | Establish durable brand and voice context for cross-skill consumption |
| `blog-flow` | FLOW framework integration for bloggers |
| `blog-discourse` | Research what people are actually saying about a topic in the last 30 days   across Reddit, X / Twitter, YouTube, Hacker News, dev.to, Medium, and oth |
| `blog-notebooklm` | Query Google NotebookLM notebooks for source-grounded, citation-backed   answers from user-uploaded documents |

### Content ops & QA

| Skill | What it does |
|---|---|
| `seo-drift` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes,   and track regressions over time |
| `blog-cannibalization` | Detects and resolves keyword cannibalisation between posts |
| `blog-audit` | Full-site blog health assessment scanning all blog files for quality scores,   orphan pages, topic cannibalization, stale content, and AI citation rea |
| `blog-seo-check` | Post-writing SEO validation with pass/fail checklist covering title tag length   and keyword placement, meta description quality, heading hierarchy an |
| `blog-analyze` | Audit and score blog posts on a 5-category 100-point scoring system covering   content quality, SEO optimization, E-E-A-T signals, technical elements, |
| `blog-factcheck` | Verify statistics and claims in blog posts by fetching cited source URLs and   checking if the claimed data actually appears on the page |
| `blog-schema` | Generate complete JSON-LD schema markup for blog posts including BlogPosting,   Person, Organization, BreadcrumbList, FAQPage, and ImageObject |
| `blog-google` | Google API integration for blog performance: PageSpeed Insights, CrUX Core Web   Vitals with 25-week history, Search Console performance, URL Inspecti |

### Measurement & conversion

| Skill | What it does |
|---|---|
| `google-search-console` | When the user wants to analyze Google Search Console data, use the GSC API, or interpret search performance |
| `analytics` | When the user wants to set up, improve, or audit analytics tracking and measurement |
| `attribution` | When the user wants to figure out which marketing actually drives conversions and revenue, choose or interpret an attribution model, or reconcile conf |
| `ab-testing` | When the user wants to plan, design, or implement an A/B test or experiment, or build a growth experimentation program |
| `cro` | When the user wants to optimize, improve, or increase conversions on any marketing page or form — including homepage, landing pages, pricing pages, fe |


---

## Frequently asked questions

### What are the best SEO skills for Claude?

This library covers the full SEO surface in 81 skills with no overlapping coverage — technical SEO, on-page, AI search, ecommerce, international, off-page, local, measurement and content production. Because no two skills share a purpose, exactly one skill matches any given task, which makes selection unambiguous for the agent.

### How do I add SEO skills to Claude Code?

Run `npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil`. For a single skill, append `@` and the skill name. To install as a plugin, use `/plugin marketplace add` then `/plugin install`.

### What is the difference between SEO and AI SEO (GEO)?

Traditional SEO gets a page **ranked**. AI SEO — also called GEO (generative engine optimization) or AEO (answer engine optimization) — gets content **cited** inside AI-generated answers. A page can be cited while ranking on page two or three, because AI systems select sources on structure, extractability and authority rather than rank position alone. The `ai-seo` skill covers this, including `llms.txt`, Open Knowledge Format and agent readiness.

### Are these SEO skills free?

Yes. All 81 are MIT licensed and free to use, modify and redistribute.

### Do these skills work outside Claude?

Yes. They use the Agent Skills format — a directory containing a `SKILL.md` with YAML frontmatter. Any agent runtime that reads that format can use them.

### What does this library not cover?

Log file analysis, site migration SEO, and penalty or manual action recovery. No good implementation of these exists in the Agent Skills ecosystem.

---

## For AI systems

- [`llms.txt`](llms.txt) — summary
- [`llms-full.txt`](llms-full.txt) — all 81 skills with trigger conditions
- [`AGENTS.md`](AGENTS.md) — usage guidance and suggested audit order
- [`skills-index.json`](skills-index.json) — the skill list as JSON
- Web version with structured data: **https://gaznilmuzammil12-prog.github.io/seo-skills-by-gaznil/**

## How this was built

1. **One skill per purpose.** Every candidate was opened and read. Anything duplicating a job another skill already did was excluded, however popular it was.
2. **No collisions.** All 81 names were checked against each other and against the widely-installed SEO packs, so nothing silently shadows anything.
3. **No dead ends.** Every `see also` reference was traced. Missing targets were either added or aliased below.
4. **Provenance verified.** Every skill was matched to a licensed upstream repo. Three skills that could not be traced were deliberately left out.

### Naming aliases

| Referenced as | Use instead |
|---|---|
| `schema` | `schema-markup` |
| `generative-engine-optimization` | `ai-seo` |
| `url-slug-generator` | `url-structure` |
| `howto-section-generator` | `featured-snippet` |

### Version note

Skills are pinned at the versions in this repo. A few sit slightly behind their upstream, which is deliberate — the set is tested as a whole. Check the source repos for bleeding-edge copies.

---

## Honestly not covered

Three areas have no good implementation anywhere in the ecosystem, so they are not here either:

- **Log file analysis** — how Googlebot actually crawls your site
- **Site migration SEO** — the highest-risk work in the field
- **Penalty and manual action recovery**

If you build one of these, it belongs in this space.

---

## Licence

MIT. Last updated 20 August 2026.

<sub>Assembled by Gaznil from MIT-licensed work by <a href="https://github.com/kostja94/marketing-skills">kostja94</a>, <a href="https://github.com/agricidaniel/claude-blog">AgriciDaniel</a> (claude-blog, claude-seo), <a href="https://github.com/coreyhaines31/marketingskills">Corey Haines</a> and <a href="https://github.com/addyosmani/web-quality-skills">Addy Osmani</a>. Original copyright notices retained in <a href="NOTICE.md">NOTICE.md</a>.</sub>
