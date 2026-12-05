# V2-250 (get_language_from_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.middleware import locale as locale_mod

pytestmark = pytest.mark.unit


def test_v2_250_c2_branch_true_authenticated(monkeypatch):
    """Phủ nhánh 1: L42→L43 (Đúng: request.user.is_authenticated là True)."""
    calls = []

    def fake_validate(value, supported):
        calls.append((value, supported))
        return "de"

    monkeypatch.setattr(locale_mod, "validate_language", fake_validate)
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=True, locale="de")
    )
    assert locale_mod.get_language_from_user(request, ["en", "de"]) == "de"
    assert calls == [("de", ["en", "de"])]


def test_v2_250_c2_branch_false_unauthenticated(monkeypatch):
    """Phủ nhánh 2: L42→thoát hàm (Sai: request.user.is_authenticated là False)."""
    calls = []
    monkeypatch.setattr(
        locale_mod, "validate_language", lambda *a, **kw: calls.append((a, kw))
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_authenticated=False, locale="en")
    )
    assert locale_mod.get_language_from_user(request, ["en", "de"]) is None
    assert calls == []
