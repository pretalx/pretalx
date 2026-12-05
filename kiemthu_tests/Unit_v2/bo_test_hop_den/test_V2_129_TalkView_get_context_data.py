"""V2-129 (TalkView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.event.current_schedule / wip_schedule, self.request.user.has_perm('schedule.view_schedule', schedule), self.scheduling_information_visible
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.agenda.views.talk import TalkMixin, TalkView

def _make_schedule(slots):
    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.order_by.return_value = slots
    talks = MagicMock()
    talks.filter.return_value = qs
    return SimpleNamespace(talks=talks)

def _make_view(
    monkeypatch,
    *,
    has_perm,
    visible,
    current_schedule=None,
    wip_schedule=None,
    speakers=("Alice",),
):
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {"base": True, **kw})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=speakers)
    view.scheduling_information_visible = visible
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm))
    event = SimpleNamespace(current_schedule=current_schedule, wip_schedule=wip_schedule)
    view.request = SimpleNamespace(user=user, event=event)
    view.get_slot_context = MagicMock(return_value={"slot_extra": "ok"})
    return view

def test_V2_129_BB_01_no_view_schedule_perm(monkeypatch):
    cur = _make_schedule(["slot1"])
    view = _make_view(monkeypatch, has_perm=False, visible=True, current_schedule=cur)
    ctx = view.get_context_data(extra=1)
    assert ctx["base"] is True
    assert ctx["extra"] == 1
    assert ctx["speakers"] == ("Alice",)
    assert "talk_slots" not in ctx
    view.get_slot_context.assert_not_called()

def test_V2_129_BB_02_has_perm_scheduling_info_hidden(monkeypatch):
    cur = _make_schedule(["slot1", "slot2"])
    view = _make_view(monkeypatch, has_perm=True, visible=False, current_schedule=cur)
    ctx = view.get_context_data()
    assert ctx["speakers"] == ("Alice",)
    assert ctx["talk_slots"] == ["slot1", "slot2"]
    assert "slot_extra" not in ctx
    view.get_slot_context.assert_not_called()

def test_V2_129_BB_03_has_perm_scheduling_info_visible(monkeypatch):
    cur = _make_schedule(["slot1"])
    view = _make_view(monkeypatch, has_perm=True, visible=True, current_schedule=cur)
    ctx = view.get_context_data()
    assert ctx["talk_slots"] == ["slot1"]
    assert ctx["slot_extra"] == "ok"
    view.get_slot_context.assert_called_once_with(["slot1"])

def test_V2_129_BB_04_fallback_to_wip_schedule(monkeypatch):
    wip = _make_schedule(["wip_slot"])
    view = _make_view(
        monkeypatch,
        has_perm=True,
        visible=True,
        current_schedule=None,
        wip_schedule=wip,
    )
    ctx = view.get_context_data()
    view.request.user.has_perm.assert_called_once_with("schedule.view_schedule", wip)
    assert ctx["talk_slots"] == ["wip_slot"]
    assert ctx["slot_extra"] == "ok"
