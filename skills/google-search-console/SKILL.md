---
name: google-search-console
description: When the user wants to analyze Google Search Console data, use the GSC API, or interpret search performance. Also use when the user mentions "Search Console," "GSC," "impressions," "low CTR," "average position," "page indexing report," "URL Inspection," "generative AI report," "search analytics API," or "GSC export." For fixing indexing problems use indexing. For a sudden drop use google-update-recovery.
license: MIT
metadata:
  version: 2.0.0
---

# Google Search Console

Read Search Console correctly, find the pages worth working on, and pull data through the API.

## Before reading any number

Record the property, search type, date range, filters, page or query view, and how fresh the data is.

- Anonymised queries are hidden, so query rows need not add up to the page or property total.
- The interface exports 1,000 rows. Use the API for more.
- Page view and property view count impressions differently. Do not mix them.
- Check the [data anomalies page](https://support.google.com/webmasters/answer/6211453) before calling a change real.
- Compare whole weeks with whole weeks, and with the same weeks last year when demand is seasonal.

## Reports

| Report | Use it for |
|---|---|
| **Performance: Search results** | Clicks, impressions, CTR, position by query, page, country, device, date, search appearance |
| **Generative AI performance** | AI Overviews, AI Mode and Discover visibility: impressions, plus clicks and CTR since December 2026 |
| **Insights** | Quick overview, trending pages and queries, query groups |
| **Page indexing** | Why URLs are not indexed. Separate pages you excluded on purpose from pages that should rank |
| **URL Inspection** | One URL: Google's chosen canonical, crawl date, live test, request indexing |
| **Sitemaps** | Read status and errors per sitemap |
| **Core Web Vitals** | Real-user groups by template. Fix with **core-web-vitals** |
| **Rich results, Merchant listings** | Invalid items by type. Samples, not full lists. Fix with **schema-markup** |
| **Links** | Top linked pages and linking sites. Sample only |
| **Manual actions, Security issues** | Check on every audit. If listed, use **google-update-recovery** |
| **Settings: Crawl stats** | Response codes, host status, crawl volume. Go deeper with **log-file-analysis** |

The **Search generative AI** control in Settings manages inclusion in those AI features separately from normal indexing. Do not change it without the owner's decision.

## Low CTR workflow

1. Filter to pages with steady position and meaningful impressions.
2. Build the site's **own** CTR by position baseline from its non-branded queries. Do not use generic industry CTR tables: ads, AI answers, maps and shopping units change what is normal for each query.
3. List pages clearly below that baseline.
4. Open the live results page. If an AI answer or a feature takes the click, a new title will not fix it (**serp-features**).
5. Where the snippet is the problem, rewrite with **title-tag** and **meta-description**. Change a small group, record the date, compare after a few weeks.

## Other high-value views

- **Close to the top**: position 5 to 20 with impressions and matching intent. Improve the page, add internal links.
- **Two pages, one query**: check **blog-cannibalization**.
- **Branded against non-branded**: report separately. Brand demand hides SEO losses.
- **Pages losing clicks for months**: **blog-decay**.

## Diagnosing a change

Pin the date, then find which segment moved: page type, query group, country, device, search type. Check releases, redirects, canonicals, indexing, demand and results page changes. Matching dates are a lead, not proof.

## API

`searchanalytics.query` ([reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query), [limits](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data)):

- `rowLimit` up to 25,000 per request; page with `startRow`.
- Up to 50,000 rows per day, per search type, per property. For large sites request one day at a time.
- Confirm the date has data first: query by `date` only.
- Since November 2026: `brandedClassification` to split branded queries, type `webMultimodal` for Lens and image searches, `filterLists` for several countries or devices in one request.
- The generative AI reports are in the interface; check the current docs before promising API access.
- Ready-made scripts: **blog-google**.

The Indexing API is only for pages with JobPosting, or BroadcastEvent inside a VideoObject. It is not a way to index normal pages.

## Monthly check

- [ ] Manual actions and Security issues are clear
- [ ] Clicks and impressions by page type, branded and non-branded
- [ ] Important pages indexed with the right canonical
- [ ] Sitemaps read without errors
- [ ] Core Web Vitals on mobile
- [ ] Rich result errors
- [ ] Generative AI visibility
- [ ] Export saved (history is limited to 16 months)

## Output

- **Finding**, with the property, dates and filters used
- **Pages affected** and clicks at stake
- **Likely cause** and other explanations still open
- **Fix**, the skill that does it, and when to check again
- **Not checked**: data that was missing or truncated
