# U005 (_deserialize_changes) — Bộ test Hộp trắng (C2)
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
