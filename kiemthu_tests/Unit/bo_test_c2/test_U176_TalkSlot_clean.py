# U176 (TalkSlot.clean) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.schedule.models import Room
from pretalx.schedule.models import slot as slot_module
from pretalx.schedule.models.slot import TalkSlot


pytestmark = pytest.mark.unit

def _make_clean_slot(*, start="start", end="end", room=None):
    slot = TalkSlot(start=start, end=end, room=room)
    if room is not None and slot.room_id is None:
        slot.room_id = 1
    slot.__dict__["event"] = SimpleNamespace()
    return slot

def _make_slot(
    *,
    start="start",
    end="end",
    room_id=None,
    room=None,
    submission=None,
    submission_id=None,
    schedule=None,
    event=None,
    id_suffix="",
):
    return SimpleNamespace(
        start=start,
        end=end,
        room_id=room_id,
        room=room,
        submission=submission,
        submission_id=submission_id,
        schedule=schedule,
        event=event,
        id_suffix=id_suffix,
    )


def test_talk_slot_clean_valid_with_visible_room(monkeypatch):
    monkeypatch.setattr(slot_module, "validate_slot_within_event", lambda v, *, event: None)
    monkeypatch.setattr(slot_module, "validate_slot_time_range", lambda *, start, end: None)
    slot = _make_clean_slot(room=Room(id=1, hidden=False))

    slot.clean()


def test_talk_slot_clean_collects_all_validation_errors(monkeypatch):
    def fake_within(value, *, event):
        raise ValidationError(f"bad {value}")

    def fake_range(*, start, end):
        raise ValidationError("bad range")

    monkeypatch.setattr(slot_module, "validate_slot_within_event", fake_within)
    monkeypatch.setattr(slot_module, "validate_slot_time_range", fake_range)
    slot = _make_clean_slot(
        start="s",
        end="e",
        room=Room(id=1, hidden=True),
    )

    with pytest.raises(ValidationError) as exc_info:
        slot.clean()

    assert exc_info.value.message_dict == {
        "start": ["bad s"],
        "end": ["bad e", "bad range"],
        "room": [slot_module.ROOM_HIDDEN_ERROR],
    }
