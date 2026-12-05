# U389 (TalkSlot.frab_slug) — Bộ test Hộp trắng (C2)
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
