"""Stop hook: the agent may only finish when the backend tests, type, lint and format checks pass.

Exit code 2 sends Claude back to work with the failure. stop_hook_active is true when
Claude is already continuing because of this hook; then we let it stop, so a check that
can't pass never loops on stage.
"""
import json
import os
import pathlib
import subprocess
import sys

data = json.load(sys.stdin)
root = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".")
backend = root / "backend"


def run(args):
    return subprocess.run(args, cwd=backend, capture_output=True, text=True, check=False)


tests = run([sys.executable, "-m", "pytest", "-q", "--no-header"])
summary = (tests.stdout.strip().splitlines() or [""])[-1]
if tests.returncode == 5:
    tests_ok, summary = True, "no approved tests yet"
else:
    tests_ok = tests.returncode == 0

lint = run([sys.executable, "-m", "ruff", "check", "."])
fmt = run([sys.executable, "-m", "ruff", "format", "--check", "."])
lint_ok = lint.returncode == 0 and fmt.returncode == 0
types = run([sys.executable, "-m", "mypy", "app"])
types_ok = types.returncode == 0

if tests_ok and lint_ok and types_ok:
    print(json.dumps({"systemMessage": f"Stop hook ran the checks: {summary}, types clean, lint clean. The agent may finish."}))
    sys.exit(0)

if data.get("stop_hook_active"):
    print(json.dumps({"systemMessage": f"Stop hook: checks still fail after one retry ({summary}). "
                      "Stopping so a human can look."}))
    sys.exit(0)

out = (
    (tests.stdout + tests.stderr if not tests_ok else "")
    + (types.stdout + types.stderr if not types_ok else "")
    + (lint.stdout + fmt.stdout if not lint_ok else "")
)
tail = "\n".join(out.strip().splitlines()[-25:])
print("Not done yet: the checks fail. Fix the code, not the tests.\n" + tail, file=sys.stderr)
sys.exit(2)
