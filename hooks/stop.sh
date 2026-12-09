#!/bin/sh
# Plugin-level Stop hook. Runs the project's own copy of the linter, and only in projects
# that have one, so repos not built on the kit are never linted.
input=$(cat)
root="${CLAUDE_PROJECT_DIR:-.}"
[ -f "$root/tools/check_docs.py" ] || exit 0
py=python3
"$py" -c "pass" >/dev/null 2>&1 || py=python
"$py" -c "pass" >/dev/null 2>&1 || { echo 'check_docs: no python interpreter found; skipping'; exit 0; }
if printf '%s' "$input" | "$py" -c 'import json,sys; d=json.load(sys.stdin); sys.exit(0 if d.get("stop_hook_active") else 1)' 2>/dev/null; then exit 0; fi
if [ ! -f "$root/docs/CURRENT.md" ] && [ ! -f "$root/docs/decisions/README.md" ]; then
  # Neither generated file yet: the bootstrap is still running and a red linter is its normal
  # state. A lite project never gets the current-state file, so the decisions index marks generation there.
  "$py" "$root/tools/check_docs.py" --root "$root" \
    || echo "check_docs found errors; not blocking because generation has not run yet (bootstrap in progress)"
  exit 0
fi
"$py" "$root/tools/check_docs.py" --root "$root" \
  || { echo 'check_docs found errors; fix them before ending the session'; exit 2; }
