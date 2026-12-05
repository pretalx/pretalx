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


def test_serialize_changes_handles_all_populated_and_none_fields():
    t_with_sub = SimpleNamespace(id=1, submission=SimpleNamespace(code="S1"))
    t_no_sub = SimpleNamespace(id=2, submission=None)
    t_cancel_with_sub = SimpleNamespace(id=3, submission=SimpleNamespace(code="S2"))
    t_cancel_no_sub = SimpleNamespace(id=4, submission=None)

    moved_full = {
        "submission": SimpleNamespace(code="S3"),
        "old_start": dt.datetime(2025, 1, 1, 9, 0),
        "new_start": dt.datetime(2025, 1, 1, 10, 0),
        "old_room": SimpleNamespace(pk=10),
        "new_room": SimpleNamespace(pk=20),
        "new_info": "Bring laptop",
        "new_slot": SimpleNamespace(id=5),
    }
    moved_empty = {
        "submission": None,
        "old_start": None,
        "new_start": None,
        "old_room": None,
        "new_room": None,
        "new_info": "",
        "new_slot": None,
    }

    result = changes._serialize_changes(
        {
            "count": 6,
            "action": "update",
            "new_talks": [t_with_sub, t_no_sub],
            "canceled_talks": [t_cancel_with_sub, t_cancel_no_sub],
            "moved_talks": [moved_full, moved_empty],
        }
    )

    assert result == {
        "count": 6,
        "action": "update",
        "new_talks": [
            {"id": 1, "submission_code": "S1"},
            {"id": 2, "submission_code": None},
        ],
        "canceled_talks": [
            {"id": 3, "submission_code": "S2"},
            {"id": 4, "submission_code": None},
        ],
        "moved_talks": [
            {
                "submission_code": "S3",
                "old_start": "2025-01-01T09:00:00",
                "new_start": "2025-01-01T10:00:00",
                "old_room": 10,
                "new_room": 20,
                "new_info": "Bring laptop",
                "new_slot_id": 5,
            },
            {
                "submission_code": None,
                "old_start": None,
                "new_start": None,
                "old_room": None,
                "new_room": None,
                "new_info": "",
                "new_slot_id": None,
            },
        ],
    }


def test_deserialize_changes_empty_payload(monkeypatch):
    event = SimpleNamespace(slug="conf")
    result = changes._deserialize_changes(
        {
            "count": 0,
            "action": "create",
            "new_talks": [],
            "canceled_talks": [],
            "moved_talks": [],
        },
        event,
    )

    assert result == {
        "count": 0,
        "action": "create",
        "new_talks": [],
        "canceled_talks": [],
        "moved_talks": [],
    }


def test_deserialize_changes_hydrates_and_skips_missing_records(monkeypatch):
    event = SimpleNamespace(slug="conf")
    sub1 = _sub(1, "S1")
    sub2 = _sub(2, "S2")
    sub3 = _sub(3, "S3")
    room1 = _room(10)
    room2 = _room(20)

    slot_new = SimpleNamespace(id=1, submission=None)
    slot_new_no_sub = SimpleNamespace(id=2, submission="orig")
    slot_cancel = SimpleNamespace(id=3, submission=None)
    slot_cancel_no_sub = SimpleNamespace(id=4, submission="orig")
    slot_moved = SimpleNamespace(id=5, submission=sub3)

    class _SubQS(list):
        def select_related(self, *args):
            return self

        def with_sorted_speakers(self):
            return self

    class _SlotQS(list):
        def select_related(self, *args):
            return self

    monkeypatch.setattr(
        changes.Submission.objects,
        "filter",
        lambda **kw: _SubQS([sub1, sub2, sub3]),
    )
    monkeypatch.setattr(
        changes.TalkSlot.objects,
        "filter",
        lambda **kw: _SlotQS(
            [slot_new, slot_new_no_sub, slot_cancel, slot_cancel_no_sub, slot_moved]
        ),
    )
    monkeypatch.setattr(
        changes.Room.objects,
        "filter",
        lambda **kw: [room1, room2],
    )

    payload = {
        "count": 4,
        "action": "update",
        "new_talks": [
            {"id": 1, "submission_code": "S1"},
            {"id": 2, "submission_code": None},
            {"id": 999, "submission_code": "S1"},
        ],
        "canceled_talks": [
            {"id": 3, "submission_code": "S2"},
            {"id": 4, "submission_code": None},
            {"id": 998, "submission_code": "S2"},
        ],
        "moved_talks": [
            {
                "submission_code": "S3",
                "old_start": "2025-01-01T09:00:00",
                "new_start": "2025-01-01T10:00:00",
                "old_room": 10,
                "new_room": 20,
                "new_info": "Updated",
                "new_slot_id": 5,
            },
            {
                "submission_code": "S3",
                "old_start": None,
                "new_start": None,
                "old_room": None,
                "new_room": None,
                "new_info": "Minimal",
                "new_slot_id": None,
            },
            {
                "submission_code": None,
                "old_start": None,
                "new_start": None,
                "old_room": None,
                "new_room": None,
                "new_info": "Ignored",
                "new_slot_id": None,
            },
        ],
    }

    result = changes._deserialize_changes(payload, event)

    assert result["new_talks"] == [slot_new, slot_new_no_sub]
    assert slot_new.submission is sub1
    assert slot_new_no_sub.submission == "orig"
    assert result["canceled_talks"] == [slot_cancel, slot_cancel_no_sub]
    assert slot_cancel.submission is sub2
    assert slot_cancel_no_sub.submission == "orig"
    assert len(result["moved_talks"]) == 2
    assert result["moved_talks"][0] == {
        "submission": sub3,
        "old_start": dt.datetime(2025, 1, 1, 9, 0),
        "new_start": dt.datetime(2025, 1, 1, 10, 0),
        "old_room": room1,
        "new_room": room2,
        "new_info": "Updated",
        "new_slot": slot_moved,
    }
    assert result["moved_talks"][1] == {
        "submission": sub3,
        "old_start": None,
        "new_start": None,
        "old_room": None,
        "new_room": None,
        "new_info": "Minimal",
        "new_slot": None,
    }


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
