# U172 (TalkList.post) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    "payload",
    (
        {"room": None},
        {"room": 999},
    ),
)
def test_talk_list_post_returns_400_when_room_unavailable(payload):
    rf = RequestFactory()
    request = rf.post(
        "/orga/schedule/talks/",
        data=json.dumps(payload),
        content_type="application/json",
    )
    request.event = SimpleNamespace(
        datetime_from=dt.datetime(2025, 5, 1, 9, 0),
        rooms=_DummyRoomQuery(first_room=None),
    )

    response = TalkList().post(request, event="conf")

    assert response.status_code == 400
    assert json.loads(response.content) == {"error": "Room unavailable."}


def test_talk_list_post_creates_slot_with_dict_room_and_explicit_times(monkeypatch):
    rf = RequestFactory()
    payload = {
        "start": "2025-05-01T10:00:00+00:00",
        "end": "2025-05-01T10:30:00+00:00",
        "duration": "30",
        "room": {"id": 7},
        "slot_type": "break",
        "title": "Coffee",
    }
    request = rf.post(
        "/orga/schedule/talks/",
        data=json.dumps(payload),
        content_type="application/json",
    )
    room = SimpleNamespace(pk=7)
    rooms_query = _DummyRoomQuery(first_room=room)
    request.event = SimpleNamespace(
        slug="conf",
        datetime_from=dt.datetime(2025, 5, 1, 9, 0),
        rooms=rooms_query,
        wip_schedule=SimpleNamespace(pk=1),
    )

    created_calls = []
    async_calls = []
    monkeypatch.setattr(
        schedule_views,
        "create_slot",
        lambda **kwargs: (created_calls.append(kwargs), SimpleNamespace(pk=55))[1],
    )
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: async_calls.append(kwargs),
    )
    monkeypatch.setattr(
        schedule_views, "serialize_break", lambda slot: {"id": slot.pk}
    )

    response = TalkList().post(request, event="conf")

    assert response.status_code == 200
    assert json.loads(response.content) == {"id": 55}
    assert rooms_query.filter_kwargs == {"pk": 7}
    assert created_calls[0]["duration"] == 30
    assert created_calls[0]["end"] == dt.datetime.fromisoformat(payload["end"])
    assert async_calls == [{"kwargs": {"event": "conf"}}]
