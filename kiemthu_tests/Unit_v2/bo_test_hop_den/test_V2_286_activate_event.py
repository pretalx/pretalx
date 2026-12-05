"""V2-286 (activate_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event (trạng thái qua activation_blockers), request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pretalx.event.domain.event as event_domain

from pretalx.event.domain.event import activate_event

def _make_event():
    return SimpleNamespace(
        is_public=False,
        save=MagicMock(),
        log_action=MagicMock(),
    )

def test_V2_286_BB_01_vetoed_by_blockers_returns_exceptions(monkeypatch):
    blockers = MagicMock(return_value=(["err1"], ["ignored"]))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")

    exceptions, extra = activate_event(event, user=user)

    assert exceptions == ["err1"]
    assert extra == []
    assert event.is_public is False
    event.save.assert_not_called()
    event.log_action.assert_not_called()

def test_V2_286_BB_02_succeeds_and_returns_extra_messages(monkeypatch):
    blockers = MagicMock(return_value=([], ["plugin ok"]))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")

    exceptions, extra = activate_event(event, user=user)

    assert exceptions == []
    assert extra == ["plugin ok"]
    assert event.is_public is True
    event.save.assert_called_once_with()
    event.log_action.assert_called_once_with(
        "pretalx.event.activate", person=user, orga=True, data={}
    )

def test_V2_286_BB_03_forwards_request_to_activation_blockers(monkeypatch):
    blockers = MagicMock(return_value=([], []))
    monkeypatch.setattr(event_domain, "activation_blockers", blockers)
    event = _make_event()
    user = SimpleNamespace(email="orga@example.com")
    req = SimpleNamespace(path="/orga/event/live/")

    exceptions, extra = activate_event(event, user=user, request=req)

    blockers.assert_called_once_with(event, check=False, request=req)
    assert exceptions == []
    assert extra == []
    assert event.is_public is True
