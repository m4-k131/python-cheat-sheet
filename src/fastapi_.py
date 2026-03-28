from typing import Annotated

from fastapi import Depends, FastAPI, Query
from pydantic import BaseModel


app = FastAPI()


class Item(BaseModel):
    name: str
    price: float


def get_db() -> str:
    return "db"


@app.get("/items/{item_id}")
def read_item(
    item_id: int,
    q: Annotated[str | None, Query()] = None,
) -> dict:
    return {"item_id": item_id, "q": q}


@app.post("/items/")
def create_item(item: Item, db: Annotated[str, Depends(get_db)]) -> Item:
    _ = db
    return item


# PYTHONPATH=src uvicorn fastapi_.app:app --reload
