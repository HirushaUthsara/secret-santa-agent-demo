"""PreToolUse hook: the approved tests are read-only for the agent.

Blocks edits to backend/tests/ and frontend/e2e/, and shell commands that change them,
and shell commands that push to main or develop (Git flow: pull requests only).
Exit code 2 blocks the tool call; stderr is the reason Claude sees.
"""
import json
import re
import sys

LOCKED = ("backend/tests/", "frontend/e2e/")

data = json.load(sys.stdin)
tool = data.get("tool_name", "")
tool_input = data.get("tool_input", {}) or {}


def block(reason):
    print("Blocked by hook: " + reason, file=sys.stderr)
    sys.exit(2)


if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
    path = str(tool_input.get("file_path") or tool_input.get("notebook_path") or "")
    path = path.replace("\\", "/")
    if any(locked in path for locked in LOCKED):
        block(
            "the approved tests are read-only for the agent. "
            "They are the definition of done. If a test looks wrong, tell the human."
        )

if tool in ("Bash", "PowerShell"):
    command = str(tool_input.get("command", "")).replace("\\", "/")
    writes = re.search(
        r"(>|\bsed\b|\btee\b|\brm\b|\bmv\b|\bcp\b|\bgit\s+(rm|mv|checkout|restore)\b"
        r"|Set-Content|Add-Content|Out-File|Remove-Item|Move-Item|Copy-Item)",
        command,
    )
    if writes and any(locked.rstrip("/") in command for locked in LOCKED):
        block("shell commands that change the approved tests are not allowed.")
    if re.search(r"\bgit\s+push\b.*\b(main|develop)\b", command):
        block("no pushes to main or develop. Push a feature branch and open a pull request.")

sys.exit(0)
