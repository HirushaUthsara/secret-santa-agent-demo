# Secret Santa draw: an AI coding agent demo

A toy app that grows one spec at a time: the basic draw is in place, and an AI coding agent adds each new rule from tests a human approved first. It holds no real people's data and no employer or client code.

The point of the demo: the agent writes the code; humans set the bar, and guardrails check every change.

## What's here
```
SPEC.md                 the rules: the definition of done
CLAUDE.md               map and rules for the coding agent
CONTRIBUTING.md         Git flow: branches, pull requests, releases, hotfixes
.pre-commit-config.yaml git hooks: the same checks at commit time
.claude/
  settings.json         hooks and deny rules (approved tests are read-only)
  hooks/                protect_tests.py, run_checks_on_stop.py
  agents/               reviewer (read-only), test-writer (drafts only)
  skills/run-checks/    how to run every check
  skills/spec-interview/ /spec-interview: the agent interviews you, then writes the spec
.github/workflows/      ci.yml: the CI/CD guardrail pipeline
.vscode/                editor settings and extensions
backend/                FastAPI + SQLite (the basic draw and API)
  tests/                approved unit and API tests (locked)
frontend/               small React page and one Playwright test
  e2e/                  approved Playwright test (locked)
tests-drafts/           test-writer drafts waiting for a human
db/ infra/              notes
scripts/                check.sh / check.ps1: the same checks as CI
```

## Guardrails, in order
1. **Spec and approved tests first.** `/spec-interview` has the agent interview you and write the new rules into `SPEC.md`. A test-writer agent can draft tests into `tests-drafts/`; a human approves them and moves them into `backend/tests/` or `frontend/e2e/`.
2. **Locked tests.** A PreToolUse hook and a deny rule stop the coding agent from editing approved tests.
3. **Stop hook.** The agent can't finish until tests and lint pass.
4. **Fresh reviewer.** A read-only reviewer agent checks the change against the spec.
5. **CI on every pull request** into `develop` or `main` (see below), including hidden tests the agent never sees.
6. **Branch rules.** `main` and `develop` only change through pull requests that pass CI; a person reviews and merges.
7. **Git hooks.** `.pre-commit-config.yaml` runs lint, format and tests at commit time.

## CI/CD pipeline (`.github/workflows/ci.yml`)
| Job | What it checks | Required to merge |
| :- | :- | :- |
| `quality` | ruff lint and format, mypy types, unit and API tests, coverage 90% or more | yes |
| `hidden-tests` | tests stored as a repo secret, never in the repo, so the agent can't see them | yes |
| `security` | gitleaks secret scan, pip-audit dependency check | yes |
| `e2e` | frontend build and one Playwright test, once `frontend/` exists | yes |
| `release` | on a push to `main` only: tag `v<version>` from `backend/pyproject.toml` and attach the built package (bump the version first) | no (runs after merge) |

The "required" column takes effect once branch protection is on. GitHub offers branch protection on private repositories only with paid plans; on GitHub Free it needs the repo to be public.

### Hidden tests
Add them as a repository secret named `HIDDEN_TESTS` (Settings, then Secrets and variables, then Actions) holding the text of one pytest file. CI writes it to a temp folder and runs it against the app. If the secret isn't set, the job says so and passes.

## Run it locally
```
cd backend
python -m pip install -e ".[dev]"
cd ..
bash scripts/check.sh          # Windows: powershell -ExecutionPolicy Bypass -File scripts\check.ps1
```

## Git flow
See `CONTRIBUTING.md`. Short version: features branch off `develop` and come back by pull request; `release/x.y` goes to `main` with a version tag and back to `develop`; `hotfix/*` starts from `main` and goes to both.
