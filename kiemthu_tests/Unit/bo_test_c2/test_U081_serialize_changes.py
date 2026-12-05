# U081 (_serialize_changes) — Bộ test Hộp trắng (C2)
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
