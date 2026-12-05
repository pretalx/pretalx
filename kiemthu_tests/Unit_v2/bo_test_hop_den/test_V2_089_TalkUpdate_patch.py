"""V2-089 (TalkUpdate.patch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, request, event, pk] → talk (wip slot theo pk), data['start'], data['room'] / talk.room, data['end'] / data['duration'], Input [self, request, event, pk] → talk.submission, data['title'] (với break), event.cfp.request_availabilities
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
def test_U144_BB_01(ev, user, room, task, warn_spy):
    _availabilities(ev, True)
    slot, sub = _talk(ev, room, at(9), at(9, 30), title="ABC")
    r3 = RoomFactory(event=ev)
    resp, data = _patch(ev, user, slot.pk, {"start": "2026-12-10T11:00:00+01:00", "room": r3.pk, "title": "X"})
    slot.refresh_from_db()
    assert slot.room_id == r3.pk and slot.start == at(10)
    assert data["title"] == "ABC" and data["room"] == r3.pk and isinstance(data["warnings"], list)
    assert warn_spy.call_args.kwargs["with_speakers"] is True
    assert resp.status_code == 200 and task.apply_async.called

@pytest.mark.django_db
def test_U144_BB_02(ev, user, room, task, warn_spy):
    _availabilities(ev, False)
    brk = _break(ev, room, at(9), at(9, 30))
    resp, data = _patch(ev, user, brk.pk, {"start": "2026-12-10T15:00:00+01:00", "duration": "45", "title": "Lunch"})
    brk.refresh_from_db()
    assert brk.room_id == room.pk and brk.start == at(14) and brk.end == at(14, 45)
    assert str(brk.description) == "Lunch" and data["title"] == "Lunch"
    assert warn_spy.call_args.kwargs["with_speakers"] is False and resp.status_code == 200

@pytest.mark.django_db
def test_U144_BB_03(ev, user, room, task):
    brk = _break(ev, room, at(9), at(9, 30))
    body = {"start": "2026-12-10T15:00:00+01:00", "end": "2026-12-10T16:00:00+01:00", "title": ""}
    resp, data = _patch(ev, user, brk.pk, body)
    brk.refresh_from_db()
    assert (brk.start, brk.end) == (at(14), at(15)) and str(brk.description) == "Coffee"
    assert resp.status_code == 200 and data["title"] == "Coffee"

@pytest.mark.django_db
def test_U144_BB_04(ev, user, room, task):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, data = _patch(ev, user, slot.pk, {})
    slot.refresh_from_db()
    assert slot.start is None and slot.room_id is None
    assert resp.status_code == 200 and data["start"] is None and task.apply_async.called

@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra talk None -> AttributeError", strict=True)
def test_U144_BB_05(ev, user, room, task):
    _talk(ev, room, at(9), at(9, 30))
    with pytest.raises(Http404):
        _patch(ev, user, 99999, {"start": "2026-12-10T12:00:00+01:00"})

@pytest.mark.django_db
@pytest.mark.parametrize("body", [{"start": "abc"}, {"start": "2026-12-10T12:00:00+01:00", "duration": "x"}],
                         ids=["U144-BB-06", "U144-BB-09"])
@pytest.mark.xfail(reason="NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400", strict=True)
def test_talkupdate_bad_input(ev, user, room, task, body):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, _ = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400

@pytest.mark.django_db
@pytest.mark.parametrize("hidden", [False, True], ids=["U144-BB-07", "U144-BB-08"])
def test_talkupdate_room_unavailable(ev, user, room, task, hidden):
    slot, _ = _talk(ev, None if not hidden else room, at(9), at(9, 30))
    body = {"start": "2026-12-10T12:00:00+01:00"}
    if hidden:
        body["room"] = RoomFactory(event=ev, hidden=True).pk
    resp, data = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400 and data == {"error": "Room unavailable."}
    slot.refresh_from_db()
    assert slot.start == at(9)
