"""V2-027 (compute_signup_warnings) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `no_capacity_slots`, `scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`), `schedule.previous_schedule` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-027 (compute_signup_warnings) — Bộ test Biên & Cận biên
from types import SimpleNamespace

import pytest

from pretalx.schedule.domain import warnings as warnings_mod
from pretalx.schedule.domain.warnings import compute_signup_warnings

pytestmark = pytest.mark.unit


class _DummyQS:
    def __init__(self, items=()):
        self._items = list(items)

    def select_related(self, *args):
        return self

    def filter(self, *args, **kwargs):
        return self

    def __iter__(self):
        return iter(self._items)


@pytest.fixture(autouse=True)
def _patch_annotations(monkeypatch):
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
            return _DummyQS([slot])
        return _DummyQS([])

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
