# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-129` (`TalkView.get_context_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/agenda/views/talk.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_129_TalkView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event.current_schedule / wip_schedule | P1: current_schedule khác None (dùng current_schedule); P2: current_schedule là None (fallback sang wip_schedule) | Không áp dụng |
| Self.request.user.has_perm('schedule.view_schedule', schedule) | P1: True (có quyền xem lịch); P2: False (không có quyền xem lịch → trả về sớm) | Không áp dụng |
| Self.scheduling_information_visible | P1: True (gọi get_slot_context và gộp vào ctx); P2: False (không gọi get_slot_context) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-129-BB-01` | Phân hoạch | current_schedule: P1; has_perm: P2 | current_schedule tồn tại, has_perm trả về False | view.get_context_data(extra=1) | ctx có speakers và extra=1, không có key talk_slots, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-02` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P2 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=False | view.get_context_data() | ctx có speakers và talk_slots từ current_schedule, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-03` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P1 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | ctx có speakers, talk_slots và các key trả về từ get_slot_context(list(talk_slots)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-04` | Phân hoạch | current_schedule: P2; has_perm: P1; scheduling_information_visible: P1 | current_schedule=None, wip_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | Kiểm tra quyền và truy vấn talks trên wip_schedule, gộp kết quả get_slot_context vào ctx | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_129_TalkView_get_context_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_129_TalkView_get_context_data.py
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
```
