"""V2-027 (compute_signup_warnings) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): no_capacity_slots, scheduled_slots (room_capacity, explicit_capacity, signup_count), schedule.previous_schedule, `scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)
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
