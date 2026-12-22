"""Rebuild skills/ from the upstream repos listed in tools/sources.json.

  python tools/build.py <work-folder>

Clones (or fast-forwards) every source into <work-folder>, copies each skill,
applies the path and name fixes below, then overlays custom/skills/.
Run tools/check.py afterwards.
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "tools/sources.json").read_text(encoding="utf-8"))
WORK = Path(sys.argv[1]).resolve()
SKIP = shutil.ignore_patterns("evals", "__pycache__", "*.pyc", ".git")


def git(*a, cwd=None):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def fetch(repo):
    d = WORK / repo.replace("/", "__")
    if d.exists():
        git("pull", "-q", "--ff-only", cwd=d)
    else:
        git("clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(d))
    return d


def put(src, dst):
    if src.is_dir():
        shutil.copytree(src, dst, ignore=SKIP, dirs_exist_ok=True)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


WORK.mkdir(parents=True, exist_ok=True)
skills = ROOT / "skills"
for d in ("skills", "agents", "scripts", "data"):
    shutil.rmtree(ROOT / d, ignore_errors=True)
origin, commits = {}, {}
for repo, spec in CFG["sources"].items():
    d = fetch(repo)
    commits[repo] = git("rev-parse", "--short", "HEAD", cwd=d)
    for name, path in spec["skills"].items():
        put(d / path, skills / name)
        origin[name] = repo
    for src, dst in spec.get("files", {}).items():
        put(d / src, ROOT / dst)
        if dst.startswith("skills/"):
            origin.setdefault(dst.split("/")[1], repo)

for f in list(skills.rglob("*.md")) + list((ROOT / "agents").glob("*.md")) + [skills / "seo/scripts/runtime.py"]:
    t = old = f.read_text(encoding="utf-8")
    name = f.relative_to(skills).parts[0] if skills in f.parents else ""
    repo = origin.get(name, "")
    for a, b in CFG["replace"].get("*", []) + CFG["replace"].get(repo, []) + CFG["replace"].get(name, []):
        t = t.replace(a, b)
    for a, b in {**CFG["rename"].get(repo, {})}.items():
        t = re.sub(rf"(?<=[`*]){re.escape(a)}(?=[`*])", b, t)
    if name and f.name == "SKILL.md" and f.parent == skills / name:
        t = re.sub(r"(?m)^name: .*$", f"name: {name}", t, count=1)
    if t != old:
        f.write_text(t, encoding="utf-8", newline="\n")

for d in sorted((ROOT / "custom/skills").iterdir()):
    put(d, skills / d.name)
    origin.setdefault(d.name, "gaznil (original)")
(ROOT / "tools/lock.json").write_text(json.dumps({"commits": commits, "origin": dict(sorted(origin.items()))}, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(list(skills.iterdir())), "skills built")
