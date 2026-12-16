# Frontend

- A small React page made with Vite: `npm create vite@latest . -- --template react` from `frontend/`.
- One page: enter names, start the draw, and look up your own match by name. Never show the whole list of pairs.
- It calls the backend at `http://localhost:8000`.
- End-to-end test: Playwright, in `frontend/e2e/` (read-only for you). Run: `npx playwright test`.
