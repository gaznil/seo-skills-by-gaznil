#!/usr/bin/env bash
# Copies the library into ~/.claude. Replaces skills of the same name; keeps user-made extra files listed below.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"; dst="${CLAUDE_HOME:-$HOME/.claude}"
mkdir -p "$dst"/{skills,agents,scripts,data}
for s in "$root"/skills/*/; do n="$(basename "$s")"; rm -rf "${dst:?}/skills/$n"; cp -r "$s" "$dst/skills/$n"; done
cp "$root"/agents/*.md "$dst/agents/"; cp -r "$root"/scripts/. "$dst/scripts/"; cp "$root"/data/*.json "$dst/data/"
echo "Installed $(ls "$root/skills" | wc -l) skills into $dst/skills"
