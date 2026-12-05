# U294 (RoomHide.perform_action) — Bộ test Hộp trắng (C2)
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


def test_room_hide_perform_action_validation_error(monkeypatch):
    view = RoomHide()
    view.object = SimpleNamespace(pk=10)
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    error_calls = []

    def fail_hide(obj, log_kwargs):
        raise ValidationError("in use")

    monkeypatch.setattr(schedule_views, "hide_room", fail_hide)
    monkeypatch.setattr(
        schedule_views.messages,
        "error",
        lambda req, msg: error_calls.append((req, msg)),
    )

    view.perform_action()

    assert error_calls == [(view.request, schedule_views.ROOM_IN_USE_ERROR)]
