# U217 (ScheduleAvailabilities.get) — Bộ test Hộp trắng (C2)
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


def test_schedule_availabilities_get_serializes_rooms_and_talks(monkeypatch):
    room_avail = SimpleNamespace(serialize=lambda full=False: {"full": full, "r": 1})
    talk_avail = SimpleNamespace(serialize=lambda full=False: {"full": full, "t": 2})
    room = SimpleNamespace(pk=4, full_availability=[room_avail])
    rooms_query = _DummyRoomQuery(rooms=[room])
    request = SimpleNamespace(
        event=SimpleNamespace(
            rooms=rooms_query,
            wip_schedule=SimpleNamespace(pk=9),
        )
    )
    monkeypatch.setattr(
        schedule_views,
        "merged_speaker_availabilities",
        lambda schedule: {101: [talk_avail]},
    )

    response = ScheduleAvailabilities().get(request, event="conf")

    assert response.status_code == 200
    assert rooms_query.prefetch_args == ("availabilities",)
    assert json.loads(response.content) == {
        "talks": {"101": [{"full": False, "t": 2}]},
        "rooms": {"4": [{"full": False, "r": 1}]},
    }
