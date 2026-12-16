---
description: Runs every check that decides "done" for this repo (backend tests, lint, and end-to-end tests when the frontend exists). Use before saying a task is finished, or when the user asks whether the build is green.
---

Run `bash scripts/check.sh` from the repo root (on Windows: `powershell -ExecutionPolicy Bypass -File scripts\check.ps1`).

Report the result in one line per check: backend tests, lint, end-to-end.
If anything fails, fix the code, not the tests. The tests in `backend/tests/` and `frontend/e2e/` are approved by a human and are read-only.
