#!/bin/sh
input=$(cat)
[ -f tools/check_docs.py ] || exit 0
py=python3
"$py" -c "pass" >/dev/null 2>&1 || py=python
"$py" -c "pass" >/dev/null 2>&1 || { echo 'check_docs: no python interpreter found; skipping'; exit 0; }
if printf '%s' "$input" | "$py" -c 'import json,sys; d=json.load(sys.stdin); sys.exit(0 if d.get("stop_hook_active") else 1)' 2>/dev/null; then exit 0; fi
if [ ! -f "$PWD/docs/CURRENT.md" ] && [ ! -f "$PWD/docs/decisions/README.md" ]; then
  # Neither generated file yet: the bootstrap is still running and a red linter is its normal
  # state. A lite project never gets the current-state file, so the decisions index marks generation there.
  "$py" tools/check_docs.py --root . || echo "check_docs found errors; not blocking because generation has not run yet (bootstrap in progress)"
  exit 0
fi
"$py" tools/check_docs.py --root . || { echo 'check_docs found errors; fix them before ending the session'; exit 2; }
