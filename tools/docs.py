"""Rebuilds every skill list in the docs from skills/ and tools/catalog.txt. Run after build.py: python tools/docs.py"""
import html, json, pathlib, re, shutil, sys
R = pathlib.Path(__file__).resolve().parent.parent
rd = lambda p: (R / p).read_text(encoding='utf-8')
def wr(p, s): (R / p).write_text(s, encoding='utf-8', newline='\n')

groups, cur = [], None
for line in rd('tools/catalog.txt').splitlines():
    if line.startswith('# '): cur = (line[2:], []); groups.append(cur)
    elif line.strip(): cur[1].append([x.strip() for x in line.split('|', 1)])
listed = [n for _, g in groups for n, _ in g]
have = sorted(p.name for p in (R / 'skills').iterdir() if (p / 'SKILL.md').exists())
if sorted(listed) != have:
    sys.exit(f'catalog.txt is out of step. Missing: {sorted(set(have)-set(listed))} Extra or repeated: {sorted(set(listed)-set(have)) or [n for n in listed if listed.count(n)>1]}')

def desc(name):
    fm = rd(f'skills/{name}/SKILL.md').split('---', 2)[1]
    m = re.search(r'^description:[ \t]*(.*(?:\n[ \t]+.*)*)', fm, re.M)
    d = re.sub(r'\s+', ' ', re.sub(r'^[>|][+-]?\s', '', m.group(1))).strip()
    if d[0] == '"': d = json.loads(d)
    elif d[0] == "'": d = d[1:-1].replace("''", "'")
    return d
def between(path, body):
    s = rd(path); a, b = '<!-- skills:start -->', '<!-- skills:end -->'
    i, j = s.index(a) + len(a), s.index(b)
    wr(path, s[:i] + '\n' + body + '\n' + s[j:])

n = len(have)
between('README.md', '\n'.join(f'\n### {t}\n\n| Skill | What it does |\n|---|---|\n' + '\n'.join(f'| `{a}` | {b} |' for a, b in g) for t, g in groups) + '\n')
between('llms.txt', '\n'.join(f'- {t}: ' + ', '.join(a for a, _ in g) for t, g in groups))
between('docs/index.html', '\n'.join(f'<tr><td>{html.escape(t)}</td><td>' + ', '.join(a for a, _ in g) + '</td></tr>' for t, g in groups))
wr('llms-full.txt', f'''# SEO Skills by Gaznil: full skill index

{n} SEO and content Agent Skills for Claude and compatible agents. Free. MIT, except three CC BY 4.0 skills (see NOTICE.md).
Repository: https://github.com/gaznil/seo-skills-by-gaznil
Install: npx skills add gaznil/seo-skills-by-gaznil

Each entry below gives the skill name and the exact conditions under which it applies.

---
''' + ''.join(f'\n## {s}\n\n{desc(s)}\n' for s in have))
wr('skills-index.json', json.dumps(have, indent=1) + '\n')
for f in ('llms.txt', 'llms-full.txt', 'skills-index.json'): shutil.copyfile(R / f, R / 'docs' / f)
bad = [f'{f}: "{m}"' for f in ('README.md','AGENTS.md','CITATION.cff','llms.txt','docs/index.html','.claude-plugin/plugin.json','.claude-plugin/marketplace.json')
       for m in re.findall(r'(?<![\d.])\d+(?= (?:SEO|skills|Agent Skills|names)\b)', rd(f)) if int(m) != n]
print(f'{n} skills listed.', 'Wrong counts: ' + ', '.join(bad) if bad else 'Counts match everywhere.')
