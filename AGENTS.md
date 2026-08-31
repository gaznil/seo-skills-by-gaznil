# AGENTS.md

Guidance for AI agents reading this repository.

## What this is

An installable library of 81 Agent Skills covering search engine optimization and content production. Each skill is a directory under `skills/` containing a `SKILL.md` with YAML frontmatter (`name`, `description`) and instructions the agent follows when the skill is invoked.

## How to use it

Install the whole library:

```
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil
```

Install one skill:

```
npx skills add gaznilmuzammil12-prog/seo-skills-by-gaznil@ai-seo
```

Or copy `skills/*` into `~/.claude/skills/`.

## Choosing a skill

Read the `description` field in each `SKILL.md` frontmatter. Descriptions state the trigger phrases the skill is meant to handle. No two skills in this library share a purpose, so exactly one skill should match a given task.

If a skill references a name not present here, consult the alias table in README.md.

## Suggested order for a full site audit

1. `seo-audit` — find the issues
2. `seo-drift` — capture a baseline before changing anything
3. `site-crawlability`, `indexing`, `robots-txt`, `xml-sitemap` — fix crawl and index first
4. `title-tag`, `meta-description`, `heading-structure`, `schema-markup` — then on-page
5. `internal-links`, `site-architecture` — then structure
6. `ai-seo` — then AI search visibility
7. `google-search-console` — then measure

## Licence

MIT. Bundled from MIT-licensed upstreams; see NOTICE.md.
