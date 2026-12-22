# AGENTS.md

Guidance for AI agents reading this repository.

## What this is

An installable library of 95 Agent Skills covering search engine optimization and content production. Each skill is a directory under `skills/` containing a `SKILL.md` with YAML frontmatter (`name`, `description`) and instructions the agent follows when the skill is invoked.

## How to use it

Install the whole library:

```
npx skills add gaznil/seo-skills-by-gaznil
```

Install one skill:

```
npx skills add gaznil/seo-skills-by-gaznil@ai-seo
```

Or clone the repo and run `bash tools/install.sh`, which also installs the blog helper programs and agents.

## Choosing a skill

Read the `description` field in each `SKILL.md` frontmatter. Descriptions state the trigger phrases the skill is meant to handle. Each job has one owner. For a broad request, load `seo`: it routes to the right skill.

## Suggested order for a full site audit

1. `seo-audit`: find the issues
2. `seo-drift`: capture a baseline before changing anything
3. `site-crawlability`, `indexing`, `robots-txt`, `xml-sitemap`, `redirects-status-codes`: fix crawl and index first
4. `keyword-research`: map one intent to one page
5. `title-tag`, `meta-description`, `heading-structure`, `schema-markup`: then on-page
6. `internal-links`, `site-architecture`: then structure
7. `ai-seo`, `seo-agentic`: then AI search and agent access
8. `google-search-console`: then measure

## Maintaining

1. `python tools/build.py <work-folder>` rebuilds `skills/`, `agents/`, `scripts/` and `data/` from the sources in `tools/sources.json`. Never edit those folders by hand; put own skills in `custom/skills/`.
2. `python tools/check.py` checks names, paths, links and references.
3. `python tools/docs.py` rebuilds the skill lists. Add new skills to `tools/catalog.txt` first.

## Licence

MIT, except three CC BY 4.0 skills. See NOTICE.md.
