import json
from pathlib import Path

import requests


def get_json(url: str, params: dict[str, str] | None = None, headers: dict[str, str] | None = None) -> object:
    r = requests.get(url, params=params, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def post_json(url: str, body: object, headers: dict[str, str] | None = None) -> object:
    r = requests.post(url, json=body, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def download_to_file(url: str, out_path: Path, headers: dict[str, str] | None = None) -> None:
    with requests.get(url, stream=True, timeout=60, headers=headers) as resp:
        resp.raise_for_status()
        out_path.write_bytes(resp.content)


def post_raw_json_string(url: str, json_text: str, headers: dict[str, str]) -> object:
    r = requests.post(url, data=json_text, headers=headers, timeout=30)
    r.raise_for_status()
    return r.json()


def with_session(base_headers: dict[str, str]) -> requests.Session:
    s = requests.Session()
    s.headers.update(base_headers)
    return s


# Usage:
# get_json("https://httpbin.org/get", params={"q": "x"})
# post_json("https://httpbin.org/post", {"a": 1})
# download_to_file("https://httpbin.org/get", Path("out.bin"))
# post_raw_json_string("https://httpbin.org/post", json.dumps({"a": 1}), {"Content-Type": "application/json"})
# with s := with_session({"Accept": "application/json"}): s.get("https://httpbin.org/get", timeout=30)
