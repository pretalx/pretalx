"""V2-109 (get_event_access_user) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.event_access_user`, `request.user.is_authenticated`, `request.is_orga_url`, `request.resolver_match.view_name`, `parent_session_key` trong `request.session` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-109 (get_event_access_user) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.views import mixins


pytestmark = pytest.mark.unit


def _make_request(
    *,
    is_authenticated=False,
    is_orga_url=False,
    view_name="agenda:schedule",
    session=None,
    event_pk=42,
):
    return SimpleNamespace(
        user=SimpleNamespace(is_authenticated=is_authenticated),
        is_orga_url=is_orga_url,
        resolver_match=SimpleNamespace(view_name=view_name),
        session=session if session is not None else {},
        event=SimpleNamespace(pk=event_pk),
    )


def test_V2_109_BB_01_returns_cached_value_immediately():
    cached = SimpleNamespace(is_authenticated=True)
    req1 = SimpleNamespace(event_access_user=cached)
    assert mixins.get_event_access_user(req1) is cached

    req2 = SimpleNamespace(event_access_user=None)
    assert mixins.get_event_access_user(req2) is None


def test_V2_109_BB_02_authenticated_request_user_returns_none():
    req = _make_request(is_authenticated=True, session={"pretalx_event_access_42": "k"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_V2_109_BB_03_orga_url_returns_none():
    req = _make_request(is_orga_url=True, session={"pretalx_event_access_42": "k"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_V2_109_BB_04_disallowed_view_name_returns_none():
    req = _make_request(view_name="cfp:start", session={"pretalx_event_access_42": "k"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_V2_109_BB_05_missing_parent_session_key_returns_none():
    req = _make_request(session={})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_V2_109_BB_06_valid_parent_session_returns_authenticated_user(monkeypatch):
    parent_user = SimpleNamespace(is_authenticated=True, email="orga@example.com")
    monkeypatch.setattr(
        mixins,
        "SessionStore",
        lambda key: SimpleNamespace(load=lambda: {"_auth_user_id": "1"}),
    )
    monkeypatch.setattr(mixins, "get_user", lambda req: parent_user)
    monkeypatch.setattr(mixins, "assert_session_not_expired", lambda data: None)

    req = _make_request(session={"pretalx_event_access_42": "parent-key"})
    assert mixins.get_event_access_user(req) is parent_user
    assert req.event_access_user is parent_user


def test_V2_109_BB_07_parent_session_unauthenticated_user_returns_none(monkeypatch):
    anon = SimpleNamespace(is_authenticated=False)
    monkeypatch.setattr(
        mixins, "SessionStore", lambda key: SimpleNamespace(load=lambda: {})
    )
    monkeypatch.setattr(mixins, "get_user", lambda req: anon)
    monkeypatch.setattr(mixins, "assert_session_not_expired", lambda data: None)

    req = _make_request(session={"pretalx_event_access_42": "parent-key"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None


def test_V2_109_BB_08_expired_parent_session_caught_and_returns_none(monkeypatch):
    parent_user = SimpleNamespace(is_authenticated=True)
    monkeypatch.setattr(
        mixins, "SessionStore", lambda key: SimpleNamespace(load=lambda: {})
    )
    monkeypatch.setattr(mixins, "get_user", lambda req: parent_user)

    def raise_expired(data):
        raise RuntimeError("expired")

    monkeypatch.setattr(mixins, "assert_session_not_expired", raise_expired)

    req = _make_request(session={"pretalx_event_access_42": "parent-key"})
    assert mixins.get_event_access_user(req) is None
    assert req.event_access_user is None
