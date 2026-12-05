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


def test_talk_slot_clean_valid_without_room(monkeypatch):
    monkeypatch.setattr(slot_module, "validate_slot_within_event", lambda v, *, event: None)
    monkeypatch.setattr(slot_module, "validate_slot_time_range", lambda *, start, end: None)
    slot = _make_clean_slot(room=None)

    slot.clean()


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


def test_talk_slot_event_prefers_submission_over_schedule():
    sub_event = SimpleNamespace(slug="sub-ev")
    sched_event = SimpleNamespace(slug="sched-ev")
    with_sub = _make_slot(
        submission=SimpleNamespace(event=sub_event),
        schedule=SimpleNamespace(event=sched_event),
    )
    without_sub = _make_slot(
        submission=None,
        schedule=SimpleNamespace(event=sched_event),
    )

    assert TalkSlot.event.func(with_sub) is sub_event
    assert TalkSlot.event.func(without_sub) is sched_event


def test_talk_slot_signup_status_branches():
    annotated = _make_slot(submission_id=1)
    annotated._annotated_signup_status = "waiting"
    assert TalkSlot.signup_status.func(annotated) == "waiting"

    no_sub = _make_slot(submission_id=None)
    assert TalkSlot.signup_status.func(no_sub) is None

    with_sub = _make_slot(
        submission_id=1,
        submission=SimpleNamespace(signup_status="available"),
    )
    assert TalkSlot.signup_status.func(with_sub) == "available"


def test_talk_slot_frab_slug_with_and_without_cleaned_title():
    event = SimpleNamespace(slug="conf")
    slot_with_title = _make_slot(
        event=event,
        id_suffix="-0",
        submission=SimpleNamespace(pk=42, title="Héllo Wörld! 2025"),
    )
    slot_empty_title = _make_slot(
        event=event,
        id_suffix="",
        submission=SimpleNamespace(pk=43, title="!!! ---"),
    )

    assert TalkSlot.frab_slug.func(slot_with_title) == "conf-42-0-hello-world-2025"
    assert TalkSlot.frab_slug.func(slot_empty_title) == "conf-43"
