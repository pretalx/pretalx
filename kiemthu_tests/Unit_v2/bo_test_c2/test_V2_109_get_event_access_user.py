# V2-109 (get_event_access_user) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _req(is_auth=False, is_orga=False, view_name="agenda:schedule", session=None):
    return SimpleNamespace(
        user=SimpleNamespace(is_authenticated=is_auth),
        is_orga_url=is_orga,
        resolver_match=SimpleNamespace(view_name=view_name),
        session=session if session is not None else {},
        event=SimpleNamespace(pk=7),
    )


def test_c2_cached_branch():
    # Phủ L126→L127 (Đúng)
    marker = SimpleNamespace(is_authenticated=True)
    req = SimpleNamespace(event_access_user=marker)
    assert mixins.get_event_access_user(req) is marker


def test_c2_condition_false_sets_none():
    # Phủ L126→L129 (Sai), L131→L147 (Sai), L147→L148 (Đúng)
    req = _req(is_auth=True, session={"pretalx_event_access_7": "k"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_c2_condition_true_success_authenticated(monkeypatch):
    # Phủ L126→L129 (Sai), L131→L141 (Đúng - try thành công), L147→L149 (Sai)
    user = SimpleNamespace(is_authenticated=True)
    monkeypatch.setattr(
        mixins, "SessionStore", lambda k: SimpleNamespace(load=lambda: {"u": 1})
    )
    monkeypatch.setattr(mixins, "get_user", lambda r: user)
    monkeypatch.setattr(mixins, "assert_session_not_expired", lambda s: None)

    req = _req(session={"pretalx_event_access_7": "pk"})
    assert mixins.get_event_access_user(req) is user
    assert req.event_access_user is user


def test_c2_condition_true_exception_and_unauthenticated(monkeypatch):
    # Phủ L131→L141 (nhánh except Exception) và L147→L148 (Đúng)
    def boom(k):
        raise ValueError("bad session")

    monkeypatch.setattr(mixins, "SessionStore", boom)
    req = _req(session={"pretalx_event_access_7": "pk"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None
