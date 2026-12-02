#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "Autonomous Skills in $ROOT:"
find "$ROOT/skills" -name "SKILL.md" | sort | while read -r f; do
  rel="${f#"$ROOT/"}"
  name="$(grep -m1 '^name:' "$f" | sed 's/^name:[[:space:]]*//')"
  printf "  - %-28s (%s)\n" "$name" "$rel"
done
