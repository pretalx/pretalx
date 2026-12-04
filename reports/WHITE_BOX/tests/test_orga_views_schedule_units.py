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


def test_serialize_slot_with_submission_minimal_optional_fields(monkeypatch):
    monkeypatch.setattr(schedule_views, "serialize_break", lambda slot: {})
    submission = SimpleNamespace(
        title="Lightning",
        sorted_speakers=[],
        submission_type=SimpleNamespace(name="Short", default_duration=15),
        track=None,
        state="submitted",
        description="",
        abstract="",
        notes="",
        duration=None,
        content_locale="en",
        do_not_record=False,
        orga_urls=SimpleNamespace(base="/orga/submissions/LT1/"),
    )
    slot = SimpleNamespace(
        pk=12,
        submission=submission,
        room=None,
        start=None,
        end=None,
    )

    result = serialize_slot(slot)

    assert result["track"] is None
    assert result["duration"] == 15
    assert result["room"] is None
    assert result["start"] is None
    assert result["end"] is None
    assert result["warnings"] == []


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


def test_talk_list_post_uses_event_start_when_start_omitted(monkeypatch):
    rf = RequestFactory()
    payload = {"room": 8}
    request = rf.post(
        "/orga/schedule/talks/",
        data=json.dumps(payload),
        content_type="application/json",
    )
    default_start = dt.datetime(2025, 5, 1, 9, 0)
    room = SimpleNamespace(pk=8)
    request.event = SimpleNamespace(
        slug="conf",
        datetime_from=default_start,
        rooms=_DummyRoomQuery(first_room=room),
        wip_schedule=SimpleNamespace(pk=1),
    )
    created_calls = []
    monkeypatch.setattr(
        schedule_views,
        "create_slot",
        lambda **kwargs: (created_calls.append(kwargs), SimpleNamespace(pk=56))[1],
    )
    monkeypatch.setattr(
        schedule_views.task_update_unreleased_schedule_changes,
        "apply_async",
        lambda **kwargs: None,
    )
    monkeypatch.setattr(
        schedule_views, "serialize_break", lambda slot: {"id": slot.pk}
    )

    response = TalkList().post(request, event="conf")

    assert response.status_code == 200
    assert created_calls[0]["start"] == default_start
    assert created_calls[0]["end"] is None
    assert created_calls[0]["duration"] is None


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


def test_room_hide_perform_action_success(monkeypatch):
    view = RoomHide()
    view.object = SimpleNamespace(pk=10)
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    hide_calls = []
    success_calls = []
    monkeypatch.setattr(
        schedule_views,
        "hide_room",
        lambda obj, log_kwargs: hide_calls.append((obj, log_kwargs)),
    )
    monkeypatch.setattr(
        schedule_views.messages,
        "success",
        lambda req, msg: success_calls.append((req, msg)),
    )

    view.perform_action()

    assert hide_calls == [(view.object, {"person": view.request.user, "orga": True})]
    assert len(success_calls) == 1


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
