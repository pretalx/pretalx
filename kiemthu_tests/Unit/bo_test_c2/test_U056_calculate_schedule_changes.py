# U056 (calculate_schedule_changes) — Bộ test Hộp trắng (C2)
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


def test_calculate_schedule_changes_first_schedule():
    schedule = SimpleNamespace(previous_schedule=None)

    assert changes.calculate_schedule_changes(schedule) == {
        "count": 0,
        "action": "create",
        "new_talks": [],
        "canceled_talks": [],
        "moved_talks": [],
    }


def test_calculate_schedule_changes_covers_new_canceled_moved_and_duplicates():
    r1 = _room(1, "Room 1 info")
    r2 = _room(2, "Room 2 info")
    t1 = dt.datetime(2025, 1, 1, 9, 0)
    t2 = dt.datetime(2025, 1, 1, 10, 0)
    t3 = dt.datetime(2025, 1, 1, 11, 0)

    sub_canceled = _sub(1, "CAN")
    sub_moved = _sub(2, "MOV")
    sub_new = _sub(3, "NEW")
    sub_gained = _sub(4, "GAIN")

    old_can_1 = _slot(10, sub_canceled, r1, t1)
    old_can_2 = _slot(11, sub_canceled, r1, t2)
    old_mov_1 = _slot(20, sub_moved, r1, t1)
    old_gain_keep = _slot(40, sub_gained, r1, t1)

    new_mov_1 = _slot(21, sub_moved, r2, t2)
    new_new_1 = _slot(30, sub_new, r1, t3)
    new_new_2 = _slot(31, sub_new, r2, t3)
    new_gain_keep = _slot(40, sub_gained, r1, t1)
    new_gain_extra = _slot(41, sub_gained, r2, t2)

    prev = SimpleNamespace(
        scheduled_talks=[old_can_1, old_can_2, old_mov_1, old_gain_keep]
    )
    curr = SimpleNamespace(
        previous_schedule=prev,
        scheduled_talks=[
            new_mov_1,
            new_new_1,
            new_new_2,
            new_gain_keep,
            new_gain_extra,
        ],
    )

    result = changes.calculate_schedule_changes(curr)

    assert result["action"] == "update"
    assert set(result["canceled_talks"]) == {old_can_1, old_can_2}
    assert set(result["new_talks"]) == {new_new_1, new_new_2, new_gain_extra}
    assert len(result["moved_talks"]) == 1
    assert result["moved_talks"][0]["submission"] is sub_moved
    assert result["moved_talks"][0]["old_room"] is r1
    assert result["moved_talks"][0]["new_room"] is r2
    assert result["count"] == 6
