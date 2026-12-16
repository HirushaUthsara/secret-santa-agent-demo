"""Approved API test for SPEC.md rule 6: you only see your own match."""

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SANTA_DB", str(tmp_path / "test.db"))
    import importlib

    import app.main

    importlib.reload(app.main)
    return TestClient(app.main.app)


def test_rule6_you_only_see_your_own_match(client):
    names = ["Ana", "Ben", "Chen", "Dev"]
    made = client.post("/draws", json={"names": names})
    assert made.status_code == 201
    draw_id, codes = made.json()["draw_id"], made.json()["codes"]
    assert sorted(codes) == sorted(names)
    assert "pairs" not in made.json()

    mine = client.get(f"/draws/{draw_id}/me", params={"code": codes["Ana"]})
    assert mine.status_code == 200
    assert mine.json()["name"] == "Ana"
    assert set(mine.json()) == {"name", "gives_to"}

    assert client.get(f"/draws/{draw_id}/me", params={"code": "wrong"}).status_code == 404
    assert client.get(f"/draws/{draw_id}").status_code in (404, 405)


def test_bad_draw_is_rejected(client):
    assert client.post("/draws", json={"names": ["Ana", "Ben"]}).status_code == 422
