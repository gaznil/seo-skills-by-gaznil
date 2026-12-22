"""Checks the built library: frontmatter, bundled paths, skill references."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
S = ROOT / "skills"
names = {d.name for d in S.iterdir()}
ext = set(json.loads((ROOT / "tools/sources.json").read_text(encoding="utf-8")).get("not_skills", []))
bad = 0
def err(*a):
    global bad; bad += 1; print(*a)
for n in sorted(names):
    p = S / n / "SKILL.md"
    if not p.exists(): err("NO SKILL.md", n); continue
    m = re.match(r"---\n(.*?)\n---\n", p.read_text(encoding="utf-8").replace("\r\n", "\n"), re.S)
    if not m: err("FRONTMATTER", n); continue
    fm = m.group(1)
    if f"name: {n}" not in fm: err("NAME", n)
    if "description:" not in fm: err("DESCRIPTION", n)
    for f in (S / n).rglob("*.md"):
        t = f.read_text(encoding="utf-8")
        rel = f.relative_to(S).as_posix()
        if "CLAUDE_PLUGIN_ROOT}/s" in t: err("PLUGIN PATH", rel)
        for r in set(re.findall(r"\$\{CLAUDE_SKILL_DIR\}/([\w./-]+\.\w+)", t)):
            if not (S / n / r).resolve().exists(): err("MISSING", rel, r)
        for r in set(re.findall(r"\]\(((?:\.\./|references/|templates/|scripts/)[^)#\s]+)", t)):
            if "/images/" not in r and not (f.parent / r).resolve().exists() and not (S / n / r).exists(): err("LINK", rel, r)
        for r in set(re.findall(r"\*\*([a-z]+(?:-[a-z]+)+)\*\*|`((?:seo|blog|ai|local|site|keyword|link|content|schema)-[a-z-]+[a-z])`", t)):
            r = r[0] or r[1]
            if r not in names and r not in ext: err("REF", rel, r)
print("problems:", bad); sys.exit(bool(bad))
