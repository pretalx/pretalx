# V2-144 (PretalxExceptionReporter.user) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.exceptions import PretalxExceptionReporter

pytestmark = pytest.mark.unit


def _make_reporter(request):
    reporter = object.__new__(PretalxExceptionReporter)
    reporter.request = request
    return reporter


def test_V2_144_BB_01_request_none():
    assert _make_reporter(None).user == ""


def test_V2_144_BB_02_request_without_user_attr():
    assert _make_reporter(SimpleNamespace()).user == ""


def test_V2_144_BB_03_request_user_none():
    assert _make_reporter(SimpleNamespace(user=None)).user == ""


def test_V2_144_BB_04_anonymous_user():
    req = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    assert _make_reporter(req).user == "an anonymous user"


def test_V2_144_BB_05_authenticated_user():
    req = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, name="Alice", email="alice@example.com")
    )
    assert _make_reporter(req).user == "Alice <alice@example.com>"
