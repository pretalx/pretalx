# U172 (TalkList.post) — Bộ test Phân hoạch
import datetime as dt
import json
import pytest
from django.http import Http404
from pretalx.common.models import ActivityLog
from pretalx.orga.views.schedule import (
    RoomHide,
    ScheduleAvailabilities,
    TalkList,
    TalkUpdate,
    serialize_slot,
)
from pretalx.schedule.domain.slot import create_slot
from pretalx.schedule.domain.warnings import get_talk_warnings
from pretalx.schedule.models import TalkSlot
from pretalx.schedule.models.room import ROOM_IN_USE_ERROR
from pretalx.submission.models.submission import SpeakerRole
from tests.factories import (
    AvailabilityFactory,
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
    TrackFactory,
)
from tests.utils import make_orga_user, make_view
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory
from tests.factories import EventFactory
from tests.utils import SimpleSession, make_orga_user


_rf = RequestFactory()

def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = SimpleSession()
    request._messages = FallbackStorage(request)
    return request

def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]

@pytest.fixture
def event():
    return EventFactory()

@pytest.fixture
def orga(event):
    return make_orga_user(event)


UTC = dt.timezone.utc

V = "pretalx.orga.views.schedule."

def at(h, m=0):
    return dt.datetime(2026, 12, 10, h, m, tzinfo=UTC)

@pytest.fixture
def ev():
    return EventFactory(timezone="Europe/Berlin", date_from=dt.date(2026, 12, 10), date_to=dt.date(2026, 12, 12))

@pytest.fixture
def user(ev):
    return make_orga_user(ev)

@pytest.fixture
def room(ev):
    return RoomFactory(event=ev)

@pytest.fixture
def task(mocker):
    return mocker.patch(V + "task_update_unreleased_schedule_changes")

def _break(ev, room=None, start=None, end=None, description="Coffee"):
    return TalkSlotFactory(submission=None, schedule=ev.wip_schedule, room=room,
                           start=start, end=end, description=description, slot_type="break")

def _load(slot):
    return TalkSlot.objects.with_display_data().with_sorted_speakers().get(pk=slot.pk)

def _talk(ev, room=None, start=None, end=None, **sub_kwargs):
    sub = SubmissionFactory(event=ev, **sub_kwargs)
    return TalkSlotFactory(submission=sub, room=room, start=start, end=end), sub

def _post(ev, user, body):
    request = build_request(ev, user, method="post", body=body)
    resp = make_view(TalkList, request, event=ev.slug).post(request, event=ev.slug)
    return resp, json.loads(resp.content)

def _avails(ev, user):
    request = build_request(ev, user)
    resp = make_view(ScheduleAvailabilities, request, event=ev.slug).get(request, event=ev.slug)
    return resp.status_code, json.loads(resp.content)

def _ser(start, end):
    return {"start": start.isoformat(), "end": end.isoformat()}

def _patch(ev, user, pk, body):
    request = build_request(ev, user, method="patch", body=body)
    resp = make_view(TalkUpdate, request, event=ev.slug, pk=pk).patch(request, event=ev.slug, pk=pk)
    return resp, json.loads(resp.content)

def _availabilities(ev, on):
    ev.cfp.fields["availabilities"] = {"visibility": "optional" if on else "do_not_ask"}
    ev.cfp.save()

@pytest.fixture
def warn_spy(mocker):
    return mocker.patch(V + "get_talk_warnings", wraps=get_talk_warnings)

def _hide(ev, user, room):
    request = build_request(ev, user, method="post")
    resp = make_view(RoomHide, request, event=ev.slug, pk=room.pk).post(request)
    room.refresh_from_db()
    logs = ActivityLog.objects.filter(action_type__endswith=".hide", object_id=room.pk, person=user, is_orga_action=True)
    return request, resp, logs.count()


@pytest.mark.django_db
def test_U172_BB_01(ev, user, room, task):
    body = {"start": "2026-12-10T10:00:00+01:00", "end": "2026-12-10T10:30:00+01:00", "room": room.pk, "title": "Coffee"}
    resp, data = _post(ev, user, body)
    slot = ev.wip_schedule.talks.get()
    assert slot.room_id == room.pk and slot.slot_type == "break" and str(slot.description) == "Coffee"
    assert resp.status_code == 200 and data["room"] == room.pk
    assert data["start"] == body["start"] and slot.start == at(9)
    task.apply_async.assert_called_once_with(kwargs={"event": ev.slug})


@pytest.mark.django_db
def test_U172_BB_02(ev, user, room, task, mocker):
    spy = mocker.patch(V + "create_slot", wraps=create_slot)
    resp, data = _post(ev, user, {"room": {"id": room.pk}, "duration": 30, "slot_type": "blocker"})
    kwargs = spy.call_args.kwargs
    assert kwargs["start"] == ev.datetime_from and kwargs["end"] is None and kwargs["duration"] == 30
    assert resp.status_code == 200 and data["slot_type"] == "blocker" and data["room"] == room.pk


@pytest.mark.django_db
@pytest.mark.parametrize(
    "body",
    ["abc", {"start": "not-a-date"}, {"start": "2026-12-10T10:00:00+01:00", "end": "xyz"}, {"duration": "abc"}],
    ids=["U172-BB-03", "U172-BB-04", "U172-BB-05", "U172-BB-06"],
)
@pytest.mark.xfail(reason="NGHI LỖI: đầu vào không được validate -> ValueError/500 thay vì 400", strict=True)
def test_talklist_bad_input(ev, user, room, task, body):
    if isinstance(body, dict):
        body = {"room": room.pk, **body}
    resp, _ = _post(ev, user, body)
    assert resp.status_code == 400


@pytest.mark.django_db
@pytest.mark.parametrize("which", ["none", "hidden", "foreign"], ids=["U172-BB-07", "U172-BB-08", "U172-BB-09"])
def test_talklist_room_unavailable(ev, user, room, task, which):
    body = {"duration": 30}
    if which == "none":
        body["start"] = "2026-12-10T10:00:00+01:00"
    else:
        other = RoomFactory(event=ev, hidden=True) if which == "hidden" else RoomFactory()
        body["room"] = other.pk
    resp, data = _post(ev, user, body)
    assert resp.status_code == 400 and data == {"error": "Room unavailable."}
    assert not ev.wip_schedule.talks.exists()
