# SEO Skills by Gaznil

**30 curated SEO skills for Claude — one skill per purpose, no overlaps, no dead ends.**

A complete SEO toolkit for Claude Code, Claude Desktop and any agent that reads Agent Skills. Covers AI search (GEO / AEO / LLMO), technical SEO, ecommerce SEO, international SEO, backlinks, local SEO, Search Console and conversion.

Most SEO skill packs are either one giant skill or fifty overlapping ones. This is neither. Every skill here does exactly one job that no other skill in the set does, and every internal reference resolves to a skill that actually exists.

---

## Install

**As a Claude Code plugin**

```bash
/plugin marketplace add gaznilmuzammil12-prog/seo-skills-by-gaznil
/plugin install seo-skills-by-gaznil
```

**With the Skills CLI**

```bash
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil
```

**A single skill**

```bash
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil@ai-seo
```

**Manually**

```bash
git clone https://github.com/gaznilmuzammil12-prog/seo-skills-by-gaznil.git
cp -r seo-skills-by-gaznil/skills/* ~/.claude/skills/
```

---

## The 30 skills

### AI search — getting cited by LLMs
| Skill | What it does |
|---|---|
| `ai-seo` | AI Overviews, ChatGPT, Perplexity, Claude, Gemini citation strategy. Covers `llms.txt`, `llms-full.txt`, OKF and WebMCP agent-readiness. |

### Strategy & architecture
| Skill | What it does |
|---|---|
| `site-architecture` | Page hierarchy, navigation, internal linking structure |
| `programmatic-seo` | Template-driven pages at scale |
| `competitors` | Comparison and alternative pages |
| `seo-cluster` | SERP-based semantic clustering, hub-and-spoke planning |

### Ecommerce
| Skill | What it does |
|---|---|
| `seo-ecommerce` | Product schema, Google Shopping visibility, marketplace keyword gaps |

### International
| Skill | What it does |
|---|---|
| `seo-hreflang` | Hreflang audit, validation and generation |

### On-page
| Skill | What it does |
|---|---|
| `page-metadata` | Hreflang, meta robots, viewport, charset |
| `open-graph` | Facebook and LinkedIn previews |
| `twitter-cards` | X link previews |
| `url-structure` | URL hierarchy, slugs, parameters |
| `serp-features` | PAA, sitelinks, knowledge panel, rich results |
| `featured-snippet` | Position zero capture |
| `entity-seo` | Knowledge Graph and entity signals |

### Media
| Skill | What it does |
|---|---|
| `seo-images` | Alt text, formats, CLS, image SERP rankings, WebP/AVIF |
| `video-optimization` | VideoObject schema, video sitemaps, key moments |
| `accessibility` | WCAG 2.2 audit |

### Technical
| Skill | What it does |
|---|---|
| `rendering-strategies` | SSR, SSG, CSR, ISR and crawler visibility |
| `indexnow` | Instant indexing for Bing and Yandex |

### Off-page
| Skill | What it does |
|---|---|
| `seo-backlinks` | Referring domains, anchor text, toxic links, link gap |
| `public-relations` | Journalist outreach, earned media, newsjacking |
| `directory-submissions` | Backlinks and DR from directory listings |
| `parasite-seo` | Third-party platform authority, with risk guidance |

### Local
| Skill | What it does |
|---|---|
| `seo-maps` | Geo-grid rank tracking, GBP audit, review intelligence, NAP checks |

### Operations
| Skill | What it does |
|---|---|
| `seo-drift` | Baseline and diff your on-page SEO. Git for SEO — catches regressions after a deploy. |

### Measurement & conversion
| Skill | What it does |
|---|---|
| `google-search-console` | GSC API, indexing reports, query analysis |
| `analytics` | GA4, event tracking, UTMs, tracking plans |
| `attribution` | Multi-touch, MMM, incrementality, reconciling conflicting numbers |
| `ab-testing` | Experiment design and significance |
| `cro` | Landing page and form conversion optimization |

---

## Design rules

1. **One skill per purpose.** No two skills solve the same problem. Skills that duplicated an existing purpose were deliberately excluded, however popular.
2. **No collisions.** Every name was checked against the widely-installed SEO packs so nothing silently shadows anything you already run.
3. **No dead ends.** Every `see also` reference was traced. Where a reference pointed at a skill that did not exist, the skill was either added or aliased in the table below.
4. **Gap-first.** Included because something was missing, not because it ranked well.

### Naming aliases

| Referenced as | Use instead |
|---|---|
| `schema` | `schema-markup` |
| `generative-engine-optimization` | `ai-seo` |
| `url-slug-generator` | `url-structure` |
| `howto-section-generator` | `featured-snippet` |

---

## Honestly not covered

Three things have no good implementation anywhere in the ecosystem, so they are not here either:

- **Log file analysis** — how Googlebot actually crawls your site
- **Site migration SEO** — the highest-risk work in the field
- **Penalty and manual action recovery**

If you build one of these, it belongs in this space.

---

## Search terms

SEO skills for Claude · Claude Code SEO plugin · AI SEO skill · GEO skill · AEO · LLMO · answer engine optimization · generative engine optimization · technical SEO agent skill · ecommerce SEO Shopify · hreflang skill · schema markup · backlink audit skill · local SEO GBP · Google Search Console skill · Core Web Vitals · agent skills SEO · claude.ai skills marketing

---

## Licence

MIT. Use it however you want.

<sub>Assembled by Gaznil from MIT-licensed work by <a href="https://github.com/coreyhaines31/marketingskills">Corey Haines</a>, <a href="https://github.com/agricidaniel/claude-seo">agricidaniel</a>, <a href="https://github.com/kostja94/marketing-skills">kostja94</a> and <a href="https://github.com/addyosmani/web-quality-skills">Addy Osmani</a>. Original copyright notices retained in <a href="NOTICE.md">NOTICE.md</a>.</sub>
