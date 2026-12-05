# U330 (CachedFile.session_key_for_request) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.models.file import CachedFile


@pytest.mark.parametrize(
    "session_key, salt, expected",
    [
        ("abc123", "export", "abc123!export"),
        (None, "export", None),
        ("", "export", None),
    ],
    ids=["U330-BB-01", "U330-BB-02", "U330-BB-03"],
)
def test_session_key_for_request(session_key, salt, expected):
    request = SimpleNamespace(session=SimpleNamespace(session_key=session_key))
    assert CachedFile.session_key_for_request(request, salt) == expected
