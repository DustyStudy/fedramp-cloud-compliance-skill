#!/usr/bin/env bash
# The checks that define "done" for this repo. CI and the Claude Stop hook both run this.
# Needs python3, plus ruff and pytest: pip install --require-hashes -r requirements-ci.txt
# `fedramp.py check` reads FedRAMP's live data, so it needs network access.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

script=skills/fedramp-cloud-compliance/scripts/fedramp.py
failures=()

run() {
  local name=$1; shift
  echo "== $name"
  if ! "$@"; then failures+=("$name"); fi
}

run "ruff" ruff check .
run "py_compile" python3 -m py_compile "$script"
run "pytest" python3 -m pytest tests -q
run "fedramp.py check" python3 "$script" check
# Only the exit code matters; the lookup text would bury real failures in the hook output.
run "lookup smoke test" python3 "$script" lookup KSI-IAM-APM VDR-TFR-PVR "AC-2(1)" >/dev/null

if ((${#failures[@]})); then
  echo
  echo "FAILED (${#failures[@]}):"
  printf '  - %s\n' "${failures[@]}"
  exit 1
fi
echo
echo "All checks passed."
