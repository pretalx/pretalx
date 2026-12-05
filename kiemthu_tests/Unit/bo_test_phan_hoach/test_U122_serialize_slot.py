# U122 (serialize_slot) — Bộ test Phân hoạch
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
def test_U122_BB_01(ev, room):
    slot = _load(_break(ev, room, at(10), at(10, 30)))
    data = serialize_slot(slot)
    assert data == {
        "id": slot.pk, "title": "Coffee", "description": "", "room": room.pk,
        "start": at(10).isoformat(), "end": at(10, 30).isoformat(), "duration": 30,
        "updated": slot.updated.isoformat(), "slot_type": "break",
    }


@pytest.mark.django_db
def test_U122_BB_02(ev):
    data = serialize_slot(_load(_break(ev, description=None)))
    assert (data["title"], data["room"], data["start"], data["end"]) == ("", None, None, None)


@pytest.mark.django_db
def test_U122_BB_03(ev, room):
    track = TrackFactory(event=ev, name="T", color="#ff0000")
    slot, sub = _talk(ev, room, at(10), at(10, 30), title="Talk", track=track, duration=30)
    for pos, name in enumerate(["A", "B"]):
        SpeakerRole.objects.create(submission=sub, speaker=SpeakerFactory(event=ev, name=name), position=pos)
    slot = _load(slot)
    data = serialize_slot(slot)
    assert data["title"] == "Talk" and data["speakers"] == [{"name": "A"}, {"name": "B"}]
    assert data["track"] == {"name": "T", "color": "#ff0000"} and data["duration"] == 30
    assert data["room"] == room.pk and data["start"] == slot.local_start.isoformat()
    assert data["start"].endswith("+01:00")
    assert data["url"] == sub.orga_urls.base and data["warnings"] == []


@pytest.mark.django_db
def test_U122_BB_04(ev):
    ev.cfp.default_type.default_duration = 45
    ev.cfp.default_type.save()
    slot, sub = _talk(ev, duration=None)
    warnings = [{"type": "room_overlap", "message": "x"}]
    data = serialize_slot(_load(slot), warnings=warnings)
    assert data["track"] is None and data["duration"] == 45
    assert (data["room"], data["start"], data["end"]) == (None, None, None)
    assert data["warnings"] == warnings and {"title", "speakers", "url"} <= set(data)
