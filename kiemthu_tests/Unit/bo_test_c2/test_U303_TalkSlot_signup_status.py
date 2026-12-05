# U303 (TalkSlot.signup_status) — Bộ test Hộp trắng (C2)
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
