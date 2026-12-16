"""Secret Santa API."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app import db
from app.draw import draw

app = FastAPI(title="Secret Santa")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
conn = db.connect()


class DrawRequest(BaseModel):
    names: list[str]


@app.post("/draws", status_code=201)
def create_draw(body: DrawRequest) -> dict:
    try:
        pairs = draw(body.names)
    except ValueError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    draw_id, codes = db.save_draw(conn, pairs)
    return {"draw_id": draw_id, "codes": codes}


@app.get("/draws/{draw_id}/me")
def my_match(draw_id: str, code: str) -> dict:
    found = db.find_match(conn, draw_id, code)
    if found is None:
        raise HTTPException(status_code=404, detail="No match for that code.")
    name, gives_to = found
    return {"name": name, "gives_to": gives_to}
