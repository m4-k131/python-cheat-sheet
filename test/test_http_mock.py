from unittest.mock import MagicMock, patch

import requests_


def test_get_json_uses_requests_get_mocked() -> None:
    with patch.object(requests_.requests, "get") as mock_get:
        mock_get.return_value.raise_for_status = MagicMock()
        mock_get.return_value.json.return_value = {"ok": True, "n": 1}
        out = requests_.get_json("https://example.test/api", params={"q": "a"})
        assert out == {"ok": True, "n": 1}
        mock_get.assert_called_once()


def test_post_json_mocked() -> None:
    with patch.object(requests_.requests, "post") as mock_post:
        mock_post.return_value.raise_for_status = MagicMock()
        mock_post.return_value.json.return_value = {"id": 99}
        assert requests_.post_json("https://example.test/p", {"a": 1}) == {"id": 99}


def test_with_session_returns_session_with_headers() -> None:
    s = requests_.with_session({"X-Test": "1"})
    assert s.headers["X-Test"] == "1"
