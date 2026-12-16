#!/usr/bin/env bash
# Every check that decides "done". Same steps as the CI quality, hidden-tests and e2e jobs.
set -u
cd "$(dirname "$0")/../backend"
status=0
echo "== Lint";  ruff check . || status=1
echo "== Format"; ruff format --check . || status=1
echo "== Types"; mypy app || status=1
echo "== Tests and coverage"
python -m pytest -q --cov; code=$?
if [ "$code" -eq 5 ]; then echo "No approved tests yet"; elif [ "$code" -ne 0 ]; then status=1; fi
if [ -n "${HIDDEN_TESTS_DIR:-}" ]; then
  echo "== Hidden tests from $HIDDEN_TESTS_DIR"
  python -m pytest -q -p no:cacheprovider "$HIDDEN_TESTS_DIR" || status=1
fi
if [ -f ../frontend/package.json ] && [ -d ../frontend/node_modules ]; then
  echo "== End-to-end"; (cd ../frontend && npx playwright test) || status=1
fi
[ "$status" -eq 0 ] && echo "ALL CHECKS PASSED" || echo "CHECKS FAILED"
exit $status
