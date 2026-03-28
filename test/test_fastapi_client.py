import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

import fastapi_


def test_get_item_route() -> None:
    client = TestClient(fastapi_.app)
    r = client.get("/items/7", params={"q": "hi"})
    assert r.status_code == 200
    body = r.json()
    assert body["item_id"] == 7
    assert body["q"] == "hi"


def test_post_item_route() -> None:
    client = TestClient(fastapi_.app)
    r = client.post("/items/", json={"name": "n", "price": 1.5})
    assert r.status_code == 200
    assert r.json()["name"] == "n"
