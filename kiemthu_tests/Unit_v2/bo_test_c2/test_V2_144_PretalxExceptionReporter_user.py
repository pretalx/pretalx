# V2-144 (PretalxExceptionReporter.user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.exceptions import PretalxExceptionReporter

pytestmark = pytest.mark.unit


def _make_reporter(request):
    reporter = object.__new__(PretalxExceptionReporter)
    reporter.request = request
    return reporter


def test_c2_no_user_returns_empty():
    # L60->L61 (Đúng)
    assert _make_reporter(None).user == ""
    assert _make_reporter(SimpleNamespace(user=None)).user == ""


def test_c2_anonymous_user():
    # L60->L62 (Sai), L62->L63 (Đúng)
    req = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    assert _make_reporter(req).user == "an anonymous user"


def test_c2_authenticated_user():
    # L60->L62 (Sai), L62->L64 (Sai)
    req = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, name="Bob", email="bob@example.com")
    )
    assert _make_reporter(req).user == "Bob <bob@example.com>"
