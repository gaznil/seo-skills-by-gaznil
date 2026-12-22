---
name: google-update-recovery
description: Diagnose a Google traffic or ranking drop and plan the recovery. Use for "traffic dropped", "we got hit by an update", core update, spam update, manual action, Google penalty, unnatural links notice, reconsideration request, "should we disavow", or a security issue in Search Console. For a drop after a site move use site-migration; for a slow decline of single posts use blog-decay.
license: MIT
metadata:
  author: Gaznil
  version: 1.0.0
---

# Google Update and Penalty Recovery

Find the real cause of a drop first, then apply only the fix that cause calls for. Most drops are not penalties, and the fix for one cause can make another worse.

**Three different things people call a "penalty":**

| What happened | How you know | Way back |
|---|---|---|
| **Manual action**: a person at Google acted | Listed in Search Console > Manual actions, with an email | Fix every affected page, then Request review |
| **Spam system**: automated | No notice. Policy breach on the site, timing near a spam update | Comply with the policy; systems may take months to learn it |
| **Core update**: a broad reassessment, not a penalty | No notice. Rankings moved across many queries around the rollout | Improve the site as a whole; no request exists |

There is no reconsideration request for core or spam updates. Do not tell a user to file one without a manual action or security issue.

## Inputs

- Search Console: Performance by date, page, query, country, device (16 months), Manual actions, Security issues, Page indexing, Crawl stats.
- What changed on the site near the date: releases, redirects, robots.txt, CMS, templates, content removed or mass-published, links bought.
- Without Search Console access, say the diagnosis is provisional and ask for exports or screenshots. Never invent figures.

## Step 1: Rule out the cheap explanations, in this order

1. **Reporting error.** Check Google's [data anomalies page](https://support.google.com/webmasters/answer/6211453). Logging faults look exactly like drops.
2. **Manual action or security issue.** Open both reports. If either lists something, go to that section below.
3. **Technical fault.** Page indexing and Crawl stats spikes, `noindex`, robots.txt, 5xx, canonicals, a broken release. Use **indexing**, **robots-txt**, **site-crawlability**. A site-wide fault drops fast; a stray `noindex` drops slowly, as pages are recrawled.
4. **Site move or URL change.** Use **site-migration**.
5. **Demand.** Clicks and impressions down while position holds: compare top queries in Google Trends and against the same weeks last year.
6. **Click loss without ranking loss.** Impressions and position hold while clicks fall: check the results page and the generative AI performance report. Use **serp-features** and **ai-seo**.

Only when these are clear, consider an update.

## Step 2: Match against confirmed updates

- Use the [Search Status Dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history) for exact start and end dates. Check it live every time; the table is a starting point.

| Confirmed update | Rollout | First full comparison week starts |
|---|---|---|
| December 2026 spam | 8 to 9 Dec 2026 | 16 Dec |
| November 2026 core | 10 to 24 Nov 2026 | 1 Dec |
| September 2026 spam | 24 Sep to 8 Oct 2026 | 15 Oct |
| August 2026 spam | 18 to 21 Aug 2026 | 28 Aug |
| June 2026 spam | 24 to 26 Jun 2026 | 3 Jul |
| May 2026 core | 21 May to 2 Jun 2026 | 9 Jun |

Google also preannounced a December 2026 core update. Verified 15 December 2026; more entries and sources are in `${CLAUDE_SKILL_DIR}/../seo/data/google-updates.json`.

- Wait at least a full week after the rollout ends. Compare that week with a week **before the rollout started**.
- Split Web, Image, Video and News; then page type, query group, country, device.
- A matching date is a lead, not proof. State confidence as high, medium or low, and name what else fits.
- Overlapping updates cannot be separated from dates alone. Say so.

## Step 3: Act by cause

### Core update

- **Small drop** (about position 2 to 4): leave the content alone. Google advises against changing pages that already perform well.
- **Large, sustained drop** (about position 4 to 29): assess the whole site against Google's [people-first questions](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), then the most affected pages first.
- For each lost query, open the pages that replaced yours and record what they do better: first-hand evidence, depth, freshness, clearer answer, better page type. Use **seo-sxo** for page type, **eeat-signals** for trust, **blog-rewrite** for the rewrite.
- No quick fixes such as removing one page element. Delete only what cannot be saved; improving or merging comes first.
- Some changes show in days, others take months, sometimes not until a later core update. Smaller unannounced updates also happen, so recovery is not limited to the big ones.

### Spam update

- Check the site against every [spam policy](https://developers.google.com/search/docs/essentials/spam-policies): scaled content abuse, site reputation abuse, expired domains, cloaking, doorway pages, hidden text, link spam, back button hijacking, hacked content.
- No breach found means no spam cleanup. Go back to Step 1.
- Breach found: fix the whole pattern, not samples.
- Link spam: once Google stops counting spammy links, the ranking they gave is gone and cannot be regained. The way forward is earned links (**link-building**), not cleanup alone.

### Manual action

1. Expand the entry: note the type, the affected URL pattern and Google's linked instructions for that type.
2. Fix **all** affected pages. Partial fixes earn no partial return.
3. Make sure Google can reach the fixed pages: no login, paywall, robots.txt block or `noindex`.
4. Keep evidence: URLs fixed, dates, link removal emails, before and after.
5. Request review once, when everything is done. The request must explain the exact issue, the steps taken and the result. If the site was bought recently, say so.
6. Reviews usually take days to weeks, link cases longer. Do not resubmit while one is open.

Request template:

```
Issue: [manual action name], affecting [pattern].
Cause: [what was done, by whom, when; plain and honest].
Fix: [what was removed or changed, with counts and dates].
Evidence: [link to sheet of URLs or links, removal attempts, examples].
Prevention: [the process that stops it happening again].
```

### Security issue

Contain and clean the hack, close the way in, update everything and rotate credentials, then request review in the Security issues report. Cleaning pages without closing the hole brings it back.

### Disavow: rarely

Use it only when there are many spammy or artificial links **and** they caused, or are likely to cause, a manual action. Try removal first. Used wrongly it can harm the site. It does not support Domain properties, and a new upload replaces the old file. Toxicity scores from tools are not a reason by themselves. See **seo-backlinks**.

## Step 4: Track it

- Take a baseline before changing anything (**seo-drift**) and log each change with its date.
- Change one group of pages at a time where possible, so results can be read.
- Review weekly by group, not by single keywords.

## Output

1. **Verdict** in one line: the cause, and confidence.
2. **Evidence**: dates, segments, figures, what was ruled out and what could not be checked.
3. **Damage**: pages and query groups that lost most clicks.
4. **Plan**: now, 30 days, 90 days; each with the pages, owner and the signal that shows it worked.
5. **Do not do**: tempting actions that do not fit this cause.
6. **Expectation**: a realistic range, stated as uncertain. Never promise a recovery date.

## Sources

- [Core updates](https://developers.google.com/search/docs/appearance/core-updates), [Spam updates](https://developers.google.com/search/docs/appearance/spam-updates), [Debugging traffic drops](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops)
- [Manual actions report](https://support.google.com/webmasters/answer/9044175), [Disavow links](https://support.google.com/webmasters/answer/2648487)
