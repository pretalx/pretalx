"""V2-282 (has_event_access_perm) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.user (quyền has_perm), request (trạng thái get_event_access_user(request), khi request.user không có quyền)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
