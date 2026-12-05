# U122 (serialize_slot) — Bộ test Hộp trắng (C2)
import datetime as dt
import json
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from django.test import RequestFactory
from pretalx.orga.views import schedule as schedule_views
from pretalx.orga.views.schedule import (
    RoomHide,
    ScheduleAvailabilities,
    TalkList,
    TalkUpdate,
    serialize_slot,
)


pytestmark = pytest.mark.unit

class _DummyRoomQuery:
    def __init__(self, rooms=None, first_room=None):
        self._rooms = rooms if rooms is not None else []
        self._first_room = first_room
        self.filter_kwargs = None
        self.prefetch_args = None

    def visible(self):
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._first_room

    def prefetch_related(self, *args):
        self.prefetch_args = args
        return self._rooms

def _make_talk_update_view(talk, room=None):
    view = TalkUpdate()
    view.kwargs = {"pk": talk.pk}
    request_event = SimpleNamespace(
        slug="conf",
        rooms=_DummyRoomQuery(first_room=room),
        cfp=SimpleNamespace(request_availabilities=True),
    )
    return view, request_event


def test_serialize_slot_without_submission(monkeypatch):
    monkeypatch.setattr(
        schedule_views, "serialize_break", lambda slot: {"id": slot.pk, "break": True}
    )
    slot = SimpleNamespace(pk=5, submission=None)

    result = serialize_slot(slot)

    assert result == {"id": 5, "break": True}


def test_serialize_slot_with_submission_full_fields(monkeypatch):
    monkeypatch.setattr(
        schedule_views, "serialize_break", lambda slot: {"base": True}
    )
    submission = SimpleNamespace(
        title="Keynote",
        sorted_speakers=[SimpleNamespace(get_display_name=lambda: "Ada")],
        submission_type=SimpleNamespace(name="Talk", default_duration=30),
        track=SimpleNamespace(name="Main", color="#112233"),
        state="accepted",
        description="Desc",
        abstract="Abs",
        notes="Notes",
        duration=45,
        content_locale="en",
        do_not_record=True,
        orga_urls=SimpleNamespace(base="/orga/submissions/KEY1/"),
    )
    start = dt.datetime(2025, 5, 1, 10, 0, tzinfo=dt.timezone.utc)
    end = dt.datetime(2025, 5, 1, 10, 45, tzinfo=dt.timezone.utc)
    slot = SimpleNamespace(
        pk=11,
        submission=submission,
        room=SimpleNamespace(pk=3),
        start=start,
        end=end,
        local_start=start,
        local_end=end,
    )

    result = serialize_slot(slot, warnings=["overlap"])

    assert result["base"] is True
    assert result["id"] == 11
    assert result["speakers"] == [{"name": "Ada"}]
    assert result["track"] == {"name": "Main", "color": "#112233"}
    assert result["duration"] == 45
    assert result["room"] == 3
    assert result["start"] == start.isoformat()
    assert result["end"] == end.isoformat()
    assert result["warnings"] == ["overlap"]
