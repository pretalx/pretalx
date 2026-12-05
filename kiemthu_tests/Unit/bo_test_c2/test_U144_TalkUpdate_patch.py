# U144 (TalkUpdate.patch) — Bộ test Hộp trắng (C2)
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


def test_talk_update_patch_returns_400_when_room_missing():
    talk = SimpleNamespace(pk=1, room=SimpleNamespace(pk=2))
    view, event = _make_talk_update_view(talk, room=None)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/1/",
        data=json.dumps({"start": "2025-05-01T10:00:00+00:00"}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    response = view.patch(request, event="conf", pk=1)

    assert response.status_code == 400
    assert json.loads(response.content) == {"error": "Room unavailable."}


def test_talk_update_patch_moves_break_updates_nonempty_description(monkeypatch):
    saved = []
    talk = SimpleNamespace(
        pk=1,
        room=SimpleNamespace(pk=2),
        submission=None,
        description="Old",
        schedule=SimpleNamespace(pk=10),
        save=lambda **kwargs: saved.append(kwargs),
    )
    room = SimpleNamespace(pk=2)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/1/",
        data=json.dumps(
            {
                "start": "2025-05-01T10:00:00+00:00",
                "end": "2025-05-01T10:30:00+00:00",
                "duration": "30",
                "title": "Lunch",
            }
        ),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    moved = []
    monkeypatch.setattr(
        schedule_views,
        "move_slot",
        lambda *args, **kwargs: moved.append((args, kwargs)),
    )
    monkeypatch.setattr(
        schedule_views, "get_talk_warnings", lambda *args, **kwargs: ["w1"]
    )
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views,
        "serialize_slot",
        lambda t, warnings=None: {"id": t.pk, "warnings": warnings},
    )

    response = view.patch(request, event="conf", pk=1)

    assert response.status_code == 200
    assert len(moved) == 1
    assert str(talk.description) == "Lunch"
    assert saved == [{"update_fields": ["description", "updated"]}]
    assert json.loads(response.content) == {"id": 1, "warnings": ["w1"]}


def test_talk_update_patch_moves_break_skips_empty_description(monkeypatch):
    saved = []
    talk = SimpleNamespace(
        pk=2,
        room=SimpleNamespace(pk=2),
        submission=None,
        description="Keep",
        schedule=SimpleNamespace(pk=10),
        save=lambda **kwargs: saved.append(kwargs),
    )
    room = SimpleNamespace(pk=2)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/2/",
        data=json.dumps({"start": "2025-05-01T10:00:00+00:00", "title": ""}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    monkeypatch.setattr(schedule_views, "move_slot", lambda *args, **kwargs: None)
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=2)

    assert response.status_code == 200
    assert talk.description == "Keep"
    assert saved == []


def test_talk_update_patch_moves_submission_without_touching_description(monkeypatch):
    talk = SimpleNamespace(
        pk=3,
        room=SimpleNamespace(pk=2),
        submission=SimpleNamespace(pk=99),
        schedule=SimpleNamespace(pk=10),
    )
    room = SimpleNamespace(pk=5)
    view, event = _make_talk_update_view(talk, room=room)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/3/",
        data=json.dumps({"start": "2025-05-01T11:00:00+00:00", "room": 5}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    monkeypatch.setattr(schedule_views, "move_slot", lambda *args, **kwargs: None)
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=3)

    assert response.status_code == 200
    assert json.loads(response.content) == {"id": 3}


def test_talk_update_patch_unschedules_when_start_missing(monkeypatch):
    talk = SimpleNamespace(pk=4, schedule=SimpleNamespace(pk=10))
    view, event = _make_talk_update_view(talk)
    rf = RequestFactory()
    request = rf.patch(
        "/orga/schedule/talks/4/",
        data=json.dumps({}),
        content_type="application/json",
    )
    request.event = event
    view.request = request
    view.get_object = lambda: talk

    unscheduled = []
    monkeypatch.setattr(
        schedule_views, "unschedule_slot", lambda t: unscheduled.append(t)
    )
    monkeypatch.setattr(schedule_views, "get_talk_warnings", lambda *a, **kw: [])
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_slot", lambda t, warnings=None: {"id": t.pk}
    )

    response = view.patch(request, event="conf", pk=4)

    assert response.status_code == 200
    assert unscheduled == [talk]
