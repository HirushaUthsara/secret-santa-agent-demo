# Secret Santa agent demo

A toy Secret Santa draw app, used in a talk on building software with AI coding agents.

The idea: a human writes the spec and approves the tests. A coding agent then builds the app, and the tests decide when it is done. The agent can't edit the approved tests.

This repository is a teaching example. It holds no real people's data and no code from any employer or client.

## What's here

- `SPEC.md`: the six rules the app must follow.

The app code and the tests come later.

## Planned stack

- Backend: FastAPI with a small database
- Frontend: a small React page
- Tests: unit tests for the draw rules, an API test, and one end-to-end browser test
