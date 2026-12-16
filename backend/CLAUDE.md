# Backend

- FastAPI app object: `app` in `backend/app/main.py`. Run it from `backend/`: `uvicorn app.main:app --reload`.
- Draw logic: `draw(names: list[str]) -> dict[str, str]` in `backend/app/draw.py` (giver to receiver). It raises `ValueError` for fewer than 3 names or a repeated name (ignoring case and spaces). Keep it separate from the API so unit tests can call it directly.
- API:
  - `POST /draws` with `{"names": [...]}` returns `{"draw_id": ..., "codes": {name: personal_code}}`. Status 201. Bad input returns 422.
  - `GET /draws/{draw_id}/me?code=...` returns only `{"name": ..., "gives_to": ...}` for that person. Unknown draw or code returns 404.
  - There is no endpoint that lists all pairs.
- Database: SQLite through Python's built-in `sqlite3`. File path from the `SANTA_DB` environment variable, default `santa.db`.
- Checks: `ruff check .`, `ruff format --check .`, `mypy app`, `python -m pytest -q --cov`. Coverage must stay at 90% or more.
- Don't add dependencies without saying why.
