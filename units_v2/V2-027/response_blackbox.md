# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-027` (`compute_signup_warnings`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/domain/warnings.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phiên yêu cầu đăng ký chưa có sức chứa | Số lượng phần tử (bước nhảy 1) | 2 phiên | 0, 1 phiên (không thể < 0) |
| Sức chứa phòng (room_capacity) | Số nguyên (bước nhảy 1) | 30 chỗ | current_capacity - 1, current_capacity, current_capacity + 1 (vd 29, 30, 31 với current_capacity = 30) |
| Số người đăng ký đã xác nhận (signup_count) | Số nguyên (bước nhảy 1) | 20 người | room_capacity - 1, room_capacity, room_capacity + 1 (vd 29, 30, 31 với room_capacity = 30) |
| Số bài bị bỏ khỏi lịch có người đăng ký | Số lượng phần tử (bước nhảy 1) | 2 bài | 0, 1 bài (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sức chứa riêng của bài nộp (explicit_capacity), Lịch trước đó (schedule.previous_schedule).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số phiên yêu cầu đăng ký chưa có sức chứa | P1: 0 phiên; P2: có từ 1 phiên trở lên | — |
| Sức chứa phòng (room_capacity) | P1: nhỏ hơn hoặc bằng sức chứa hiệu lực (không cảnh báo); P2: lớn hơn sức chứa hiệu lực (cảnh báo phòng quá lớn) | — |
| Sức chứa riêng của bài nộp (explicit_capacity) | P1: có giá trị số nguyên; P2: None (dùng sức chứa phòng) | — |
| Số người đăng ký đã xác nhận (signup_count) | P1: nhỏ hơn hoặc bằng sức chứa phòng (không cảnh báo); P2: lớn hơn sức chứa phòng (cảnh báo quá tải) | — |
| Lịch trước đó (schedule.previous_schedule) | P1: None (không có lịch trước); P2: có lịch trước nhưng không có bài bị bỏ; P3: có lịch trước và có bài bị bỏ | — |
| Số bài bị bỏ khỏi lịch có người đăng ký | P1: 0 bài (không cảnh báo); P2: có từ 1 bài trở lên (cảnh báo bài bị bỏ có người đăng ký) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-027-BB-01` | Phân hoạch | no_capacity_slots: P1; scheduled_slots: P1; previous_schedule: P1 | Lịch trống, previous_schedule=None | compute_signup_warnings(schedule) | Cả 4 danh sách trong dict đều rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-02` | Phân hoạch | no_capacity_slots: P2; scheduled_slots: P1; previous_schedule: P1 | 1 slot yêu cầu signup không có capacity | compute_signup_warnings(schedule) | signup_no_capacity có 1 phần tử; 3 khóa khác rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-03` | Phân hoạch | scheduled_slots: P3 (room_capacity > explicit_capacity) | room_capacity=50, explicit_capacity=30, signup_count=20 | compute_signup_warnings(schedule) | signup_room_too_large có 1 phần tử (room_capacity=50, current_capacity=30); signup_overfull rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-04` | Phân hoạch | scheduled_slots: P4 & P5 (explicit_capacity=None, signup_count > room_capacity) | room_capacity=20, explicit_capacity=None, signup_count=25 | compute_signup_warnings(schedule) | signup_room_too_large rỗng; signup_overfull có 1 phần tử (signup_count=25) | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-05` | Phân hoạch | previous_schedule: P2 (không có dropped_ids) | previous_ids={1}, current_ids={1, 2} | compute_signup_warnings(schedule) | signup_dropped_with_attendees rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-06` | Phân hoạch | previous_schedule: P4 (có dropped_ids và có attendee) | previous_ids={1, 2}, current_ids={2}, sub 1 có signup_count=4 | compute_signup_warnings(schedule) | signup_dropped_with_attendees có 1 phần tử {'submission': sub1, 'signup_count': 4} | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-07` | Cận biên | room_capacity = current_capacity - 1 (29 < 30) | room_capacity=29, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | signup_room_too_large == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-08` | Biên | room_capacity = current_capacity (30 == 30) | room_capacity=30, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | signup_room_too_large == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-09` | Cận biên | room_capacity = current_capacity + 1 (31 > 30) | room_capacity=31, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | len(signup_room_too_large) == 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-10` | Cận biên | signup_count = room_capacity - 1 (29 < 30) | room_capacity=30, explicit_capacity=None, signup_count=29 | compute_signup_warnings(schedule) | signup_overfull == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-11` | Biên | signup_count = room_capacity (30 == 30) | room_capacity=30, explicit_capacity=None, signup_count=30 | compute_signup_warnings(schedule) | signup_overfull == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-12` | Cận biên | signup_count = room_capacity + 1 (31 > 30) | room_capacity=30, explicit_capacity=None, signup_count=31 | compute_signup_warnings(schedule) | len(signup_overfull) == 1 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py
"""V2-027 (compute_signup_warnings) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): no_capacity_slots, room_capacity, signup_count, dropped_with_attendees
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): explicit_capacity, schedule.previous_schedule
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import warnings as warnings_mod
from pretalx.schedule.domain.warnings import compute_signup_warnings

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

class _DummyQS:
    def __init__(self, items=()):
        self._items = list(items)

    def select_related(self, *args):
        return self

    def filter(self, *args, **kwargs):
        return self

    def values_list(self, *args, **kwargs):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)

def _make_schedule(
    *,
    no_cap_slots=(),
    scheduled_slots=(),
    previous_ids=None,
    current_ids=(),
):
    def _talks_filter(**kwargs):
        if kwargs.get("room__capacity__isnull") is True:
            return _DummyQS(no_cap_slots)
        if kwargs.get("room__capacity__isnull") is False:
            return _DummyQS(scheduled_slots)
        return _DummyQS(current_ids)

    prev = None
    if previous_ids is not None:
        prev = SimpleNamespace(scheduled_talks=_DummyQS(previous_ids))
    return SimpleNamespace(
        talks=SimpleNamespace(filter=_talks_filter),
        previous_schedule=prev,
    )

@pytest.fixture(autouse=True)
def _patch_annotations(monkeypatch):
    monkeypatch.setattr(warnings_mod, "annotate_slot_requires_signup", lambda qs: qs)
    monkeypatch.setattr(warnings_mod, "annotate_slot_confirmed_signup_count", lambda qs: qs)
    monkeypatch.setattr(warnings_mod, "annotate_confirmed_signup_count", lambda qs: qs)

def _make_slot(room_cap, explicit_cap=None, signup_count=0):
    sub = SimpleNamespace(attendee_signup_capacity=explicit_cap)
    room = SimpleNamespace(capacity=room_cap)
    return SimpleNamespace(
        submission=sub,
        room=room,
        _annotated_confirmed_signup_count=signup_count,
    )

def test_V2_027_BB_01_empty_schedule_no_previous():
    sched = _make_schedule()
    res = compute_signup_warnings(sched)
    assert res == {
        "signup_room_too_large": [],
        "signup_no_capacity": [],
        "signup_overfull": [],
        "signup_dropped_with_attendees": [],
    }

def test_V2_027_BB_02_no_capacity_slot():
    slot = _make_slot(room_cap=None, explicit_cap=None)
    sched = _make_schedule(no_cap_slots=[slot])
    res = compute_signup_warnings(sched)
    assert len(res["signup_no_capacity"]) == 1
    assert res["signup_no_capacity"][0]["slot"] is slot
    assert res["signup_room_too_large"] == []
    assert res["signup_overfull"] == []

def test_V2_027_BB_03_room_too_large():
    slot = _make_slot(room_cap=50, explicit_cap=30, signup_count=20)
    sched = _make_schedule(scheduled_slots=[slot])
    res = compute_signup_warnings(sched)
    assert len(res["signup_room_too_large"]) == 1
    assert res["signup_room_too_large"][0]["room_capacity"] == 50
    assert res["signup_room_too_large"][0]["current_capacity"] == 30
    assert res["signup_overfull"] == []

def test_V2_027_BB_04_overfull_with_implicit_room_capacity():
    slot = _make_slot(room_cap=20, explicit_cap=None, signup_count=25)
    sched = _make_schedule(scheduled_slots=[slot])
    res = compute_signup_warnings(sched)
    assert res["signup_room_too_large"] == []
    assert len(res["signup_overfull"]) == 1
    assert res["signup_overfull"][0]["signup_count"] == 25

def test_V2_027_BB_05_previous_schedule_no_dropped():
    sched = _make_schedule(previous_ids=[1], current_ids=[1, 2])
    res = compute_signup_warnings(sched)
    assert res["signup_dropped_with_attendees"] == []

def test_V2_027_BB_06_previous_schedule_dropped_with_attendees(monkeypatch):
    dropped_sub = SimpleNamespace(pk=1, _annotated_confirmed_signup_count=4)
    monkeypatch.setattr(
        warnings_mod.Submission,
        "objects",
        SimpleNamespace(filter=lambda **kw: _DummyQS([dropped_sub])),
    )
    sched = _make_schedule(previous_ids=[1, 2], current_ids=[2])
    res = compute_signup_warnings(sched)
    assert res["signup_dropped_with_attendees"] == [
        {"submission": dropped_sub, "signup_count": 4}
    ]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

class _DummyQS_bva:
    def __init__(self, items=()):
        self._items = list(items)

    def select_related(self, *args):
        return self

    def filter(self, *args, **kwargs):
        return self

    def __iter__(self):
        return iter(self._items)

@pytest.fixture(autouse=True)
def _patch_annotations_bva(monkeypatch):
    monkeypatch.setattr(warnings_mod, "annotate_slot_requires_signup", lambda qs: qs)
    monkeypatch.setattr(warnings_mod, "annotate_slot_confirmed_signup_count", lambda qs: qs)

def _run_single_slot(room_cap, explicit_cap, signup_count):
    slot = SimpleNamespace(
        submission=SimpleNamespace(attendee_signup_capacity=explicit_cap),
        room=SimpleNamespace(capacity=room_cap),
        _annotated_confirmed_signup_count=signup_count,
    )

    def _talks_filter(**kwargs):
        if kwargs.get("room__capacity__isnull") is False:
            return _DummyQS_bva([slot])
        return _DummyQS_bva([])

    sched = SimpleNamespace(talks=SimpleNamespace(filter=_talks_filter), previous_schedule=None)
    return compute_signup_warnings(sched)

def test_V2_027_BB_07_room_cap_below_current_cap():
    res = _run_single_slot(room_cap=29, explicit_cap=30, signup_count=0)
    assert res["signup_room_too_large"] == []

def test_V2_027_BB_08_room_cap_equal_current_cap():
    res = _run_single_slot(room_cap=30, explicit_cap=30, signup_count=0)
    assert res["signup_room_too_large"] == []

def test_V2_027_BB_09_room_cap_above_current_cap():
    res = _run_single_slot(room_cap=31, explicit_cap=30, signup_count=0)
    assert len(res["signup_room_too_large"]) == 1

def test_V2_027_BB_10_signup_count_below_room_cap():
    res = _run_single_slot(room_cap=30, explicit_cap=None, signup_count=29)
    assert res["signup_overfull"] == []

def test_V2_027_BB_11_signup_count_equal_room_cap():
    res = _run_single_slot(room_cap=30, explicit_cap=None, signup_count=30)
    assert res["signup_overfull"] == []

def test_V2_027_BB_12_signup_count_above_room_cap():
    res = _run_single_slot(room_cap=30, explicit_cap=None, signup_count=31)
    assert len(res["signup_overfull"]) == 1
```
