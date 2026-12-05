# U330 (CachedFile.session_key_for_request) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.models.file import CachedFile


pytestmark = pytest.mark.unit


def test_session_key_for_request_returns_salted_key_when_present():
    request = RequestFactory().get("/")
    request.session = SimpleNamespace(session_key="session-123")

    assert CachedFile.session_key_for_request(request, "export") == "session-123!export"


@pytest.mark.parametrize("session_key", (None, ""))
def test_session_key_for_request_returns_none_when_session_key_missing(session_key):
    request = RequestFactory().get("/")
    request.session = SimpleNamespace(session_key=session_key)

    assert CachedFile.session_key_for_request(request, "export") is None
