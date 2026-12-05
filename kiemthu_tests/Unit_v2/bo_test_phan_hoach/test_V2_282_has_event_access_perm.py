"""V2-282 (has_event_access_perm) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.user` (quyền `has_perm`), `request` (trạng thái `get_event_access_user(request)`, khi `request.user` không có quyền) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-282 (has_event_access_perm) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pretalx.common.views.mixins as mixins_mod
from pretalx.common.views.mixins import has_event_access_perm


def test_V2_282_BB_01_request_user_has_perm_returns_true(monkeypatch):
    fallback = MagicMock()
    monkeypatch.setattr(mixins_mod, "get_event_access_user", fallback)
    user = SimpleNamespace(has_perm=lambda perm, obj: True)
    req = SimpleNamespace(user=user)

    assert has_event_access_perm(req, "event.view", object()) is True
    fallback.assert_not_called()


def test_V2_282_BB_02_fallback_user_has_perm_returns_true(monkeypatch):
    fallback_user = SimpleNamespace(has_perm=lambda perm, obj: True)
    monkeypatch.setattr(
        mixins_mod, "get_event_access_user", lambda request: fallback_user
    )
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is True


def test_V2_282_BB_03_fallback_user_lacks_perm_returns_false(monkeypatch):
    fallback_user = SimpleNamespace(has_perm=lambda perm, obj: False)
    monkeypatch.setattr(
        mixins_mod, "get_event_access_user", lambda request: fallback_user
    )
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is False


def test_V2_282_BB_04_no_fallback_user_returns_false(monkeypatch):
    monkeypatch.setattr(mixins_mod, "get_event_access_user", lambda request: None)
    req = SimpleNamespace(user=SimpleNamespace(has_perm=lambda perm, obj: False))

    assert has_event_access_perm(req, "event.view", object()) is False
