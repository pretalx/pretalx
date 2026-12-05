# U057 (_handle_submission_move) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import changes


pytestmark = pytest.mark.unit

class _HashableNamespace(SimpleNamespace):
    def __hash__(self):
        return id(self)

    def __eq__(self, other):
        return self is other

def _slot(
    slot_id,
    submission,
    room=None,
    start=None,
    local_start=None,
):
    return _HashableNamespace(
        id=slot_id,
        submission=submission,
        submission_id=submission.pk if submission else None,
        room=room,
        room_id=room.pk if room else None,
        start=start,
        local_start=local_start or start,
    )

def _sub(pk, code):
    return _HashableNamespace(pk=pk, code=code)

def _room(pk, speaker_info="info"):
    return _HashableNamespace(pk=pk, id=pk, speaker_info=speaker_info)


def test_handle_submission_move_diff_positive_negative_and_zero():
    sub = _sub(1, "S1")
    r1 = _room(1, "R1")
    r2 = _room(2, "R2")
    t1 = dt.datetime(2025, 1, 1, 9, 0)
    t2 = dt.datetime(2025, 1, 1, 10, 0)
    t3 = dt.datetime(2025, 1, 1, 11, 0)

    # Matching slot (filtered out) + 2 old vs 1 new -> diff > 0 (1 canceled, 1 moved)
    same_old = _slot(1, sub, r1, t1)
    same_new = _slot(1, sub, r1, t1)
    old_a = _slot(2, sub, r1, t2)
    old_b = _slot(3, sub, r1, t3)
    new_a = _slot(4, sub, r2, t2)

    new, canceled, moved = changes._handle_submission_move(
        sub,
        {1: same_old, 2: old_a, 3: old_b},
        {1: same_new, 4: new_a},
    )
    assert new == []
    assert canceled == [old_a]
    assert len(moved) == 1
    assert moved[0]["new_slot"] is new_a

    # 1 old vs 2 new -> diff < 0 (1 new, 1 moved)
    new2, canceled2, moved2 = changes._handle_submission_move(
        sub,
        {2: old_a},
        {4: new_a, 5: _slot(5, sub, r2, t3)},
    )
    assert len(new2) == 1
    assert canceled2 == []
    assert len(moved2) == 1

    # 1 old vs 1 new -> diff == 0 (0 new, 0 canceled, 1 moved)
    new3, canceled3, moved3 = changes._handle_submission_move(
        sub,
        {2: old_a},
        {4: new_a},
    )
    assert new3 == []
    assert canceled3 == []
    assert len(moved3) == 1
