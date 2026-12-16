# Secret Santa draw app

A toy app for a talk demo. Read `SPEC.md` first: it is the definition of done.

## Map
- `backend/`: FastAPI app in `backend/app/`, SQLite database. See `backend/CLAUDE.md`.
- `frontend/`: small React page (Vite). See `frontend/CLAUDE.md`.
- `backend/tests/` and `frontend/e2e/`: approved tests. **Read-only for you.**
- `tests-drafts/`: where the test-writer agent puts draft tests for a human to approve.
- New features start with `/spec-interview`: interview the human, then add the approved rules to `SPEC.md`.
- `db/`, `infra/`: notes only for now.

## Commands
- All checks: `bash scripts/check.sh` (Windows: `powershell -ExecutionPolicy Bypass -File scripts\check.ps1`)
- Backend tests only: `cd backend && python -m pytest -q`
- Lint: `cd backend && ruff check .`

## Rules
- Never edit `backend/tests/` or `frontend/e2e/`. If a test looks wrong, say so and stop. A hook blocks these edits.
- Done means every check in `scripts/check.sh` passes.
- Git flow: work on a `feature/<short-name>` branch off `develop`. Open a pull request into `develop`. Never commit or push to `main` or `develop` directly. See `CONTRIBUTING.md`.
