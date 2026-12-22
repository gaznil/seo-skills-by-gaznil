---
name: seo
description: Router and shared toolkit for the SEO library. Use when an SEO request is broad ("do SEO for my site", "where do I start", "which SEO skill") or when another seo-* skill needs its bundled scripts set up. For a specific task go straight to that skill.
license: MIT
metadata:
  version: 3.0.0
---

# SEO: where to start

Pick the skill that owns the job. Load one or two, not all.

| The user wants | Use |
|---|---|
| A plan, priorities, roadmap | **seo-strategy** |
| "What is wrong with my site?" | **seo-audit** |
| Traffic dropped, penalty, Google update | **google-update-recovery** |
| To show up in ChatGPT, AI Overviews, Perplexity (GEO, AEO) | **ai-seo** |
| One post checked for AI citations | **blog-geo** |
| AI agents able to use the site, llms.txt, WebMCP | **seo-agentic** |
| Products in AI shopping answers | **ai-shopping-visibility** |
| A local business in AI answers | **local-ai-visibility** |
| Google Business Profile, map pack | **local-seo**, then **seo-maps** for grids and reviews |
| Online store | **seo-ecommerce**; a Shopify store you run: **seo-shopify** |
| Filter and sort URLs out of control | **faceted-navigation** |
| Keywords and page mapping | **keyword-research**, then **seo-cluster** |
| Page ranks badly though it is "optimised" | **seo-sxo** |
| Moving domain, CMS or URLs | **site-migration** |
| Redirects, 404s, status codes | **redirects-status-codes** |
| Pages not indexed | **indexing** |
| What Googlebot really crawls | **log-file-analysis** |
| Search Console data | **google-search-console** |
| Links | **link-building** to earn them, **seo-backlinks** to analyse them |
| Something written | **seo-content-brief**, then **blog-write** |
| Old posts fading | **blog-decay**, then **blog-rewrite** |
| Watch for regressions after a release | **seo-drift** |

**Suggested order for a full job:** seo-audit, fix indexing and technical faults, keyword-research, on-page, content, links, then ai-seo and measurement.

## Shared toolkit

`scripts/` holds the helper programs that `seo-drift`, `seo-backlinks`, `seo-ecommerce`, `seo-images`, `seo-hreflang`, `seo-cluster`, `seo-agentic`, `seo-shopify` and `seo-sxo` call. They need Python 3.11 to 3.14 and Bash (Git Bash on Windows).

Set up once. It creates a private environment and does not touch the system Python:

```bash
"${CLAUDE_SKILL_DIR}/scripts/claude-seo" setup
"${CLAUDE_SKILL_DIR}/scripts/claude-seo" doctor
```

If a skill reports the runtime is not ready, tell the user, run `setup` once they agree, and retry. Without it, those skills still work from their written method using normal page fetches; say which measurements were skipped.

Paid data (DataForSEO) and Google APIs are optional. Never run a paid call without showing the cost and getting a yes.

Shared references live in `references/`. The toolkit is from [claude-seo](https://github.com/agricidaniel/claude-seo) by AgriciDaniel, MIT (`LICENSE.txt`).
