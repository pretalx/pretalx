# U388 (TalkSlot.event) — Bộ test Hộp trắng (C2)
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
