# How we work: Git flow

We follow Atlassian's Gitflow Workflow guide (https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow, read 16 Dec 2026), with every merge done as a pull request.

| Branch | Comes from | Merges into |
| :- | :- | :- |
| `main` | | Released code only. Each release is tagged `vX.Y.Z`. |
| `develop` | `main` | Where finished features come together. |
| `feature/<name>` | `develop` | `develop`, by pull request |
| `release/X.Y` | `develop` | `main` (tagged `vX.Y.0`), then back into `develop` |
| `hotfix/<name>` | `main` | `main` (tagged with the next patch, for example `v0.1.1`), then `develop` |

Atlassian's own summary of the flow:
- A develop branch is created from main.
- A release branch is created from develop.
- Feature branches are created from develop.
- When a feature is complete it is merged into the develop branch.
- When the release branch is done it is merged into develop and main.
- If an issue in main is detected a hotfix branch is created from main.
- Once the hotfix is complete it is merged to both develop and main.

## Where we differ from the guide
- Release branches are named `release/X.Y` (our choice); Atlassian's example uses `release/0.1.0`.
- Atlassian calls Gitflow "a legacy Git workflow" and says trunk-based workflows are now preferred. We keep Gitflow because the team works with versioned releases; the guardrails below work the same in either model.

## Rules
- Nobody pushes straight to `main` or `develop`. Every change goes through a pull request.
- CI must pass before merge, and a person reviews and merges every pull request. The reviewer agent can comment; it can't approve. On a team, require at least one approval; GitHub doesn't let authors approve their own pull requests, so this solo demo repo requires none.
- Git hooks (`.pre-commit-config.yaml`) run lint, format and tests at commit time: `pip install pre-commit && pre-commit install`.
- The coding agent works only on `feature/*` branches. A hook blocks it from pushing to `main` or `develop`.
- The `release` job in CI tags `main` with the version in `backend/pyproject.toml` after a release or hotfix merge, so bump the version on the release or hotfix branch.

## Commands
Start a feature:
```
git switch develop && git pull
git switch -c feature/draw-api
# ... work, commit ...
git push -u origin feature/draw-api   # then open a pull request into develop
```
Cut a release:
```
git switch develop && git pull
git switch -c release/0.1
# set the version in backend/pyproject.toml, fix only release blockers
# open a pull request into main; after it merges, CI tags v0.1.0
# then open a pull request from release/0.1 back into develop
```
Hotfix:
```
git switch main && git pull
git switch -c hotfix/fix-name
# bump the patch version, open a pull request into main, then one from the hotfix branch into develop
```
