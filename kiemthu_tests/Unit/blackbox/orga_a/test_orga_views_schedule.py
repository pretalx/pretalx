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

from .conftest import build_request, msgs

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


# ---------------------------- serialize_slot ----------------------------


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


def _talk(ev, room=None, start=None, end=None, **sub_kwargs):
    sub = SubmissionFactory(event=ev, **sub_kwargs)
    return TalkSlotFactory(submission=sub, room=room, start=start, end=end), sub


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


@pytest.mark.django_db
@pytest.mark.parametrize("duration, expected", [(0, 45), (1, 1)], ids=["U122-BB-05", "U122-BB-06"])
def test_serialize_duration(ev, room, duration, expected):
    ev.cfp.default_type.default_duration = 45
    ev.cfp.default_type.save()
    slot, sub = _talk(ev, room, at(10), at(10, 30), duration=duration)
    assert serialize_slot(_load(slot))["duration"] == expected


# ---------------------------- TalkList.post ----------------------------


def _post(ev, user, body):
    request = build_request(ev, user, method="post", body=body)
    resp = make_view(TalkList, request, event=ev.slug).post(request, event=ev.slug)
    return resp, json.loads(resp.content)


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


@pytest.mark.django_db
@pytest.mark.parametrize("duration, passed", [(0, None), (1, 1)], ids=["U172-BB-10", "U172-BB-11"])
def test_talklist_duration(ev, user, room, task, mocker, duration, passed):
    spy = mocker.patch(V + "create_slot", wraps=create_slot)
    resp, _ = _post(ev, user, {"room": room.pk, "duration": duration})
    assert resp.status_code == 200 and spy.call_args.kwargs["duration"] == passed
    if passed == 1:
        assert ev.wip_schedule.talks.get().duration == 1


# ---------------------------- ScheduleAvailabilities.get ----------------------------


def _avails(ev, user):
    request = build_request(ev, user)
    resp = make_view(ScheduleAvailabilities, request, event=ev.slug).get(request, event=ev.slug)
    return resp.status_code, json.loads(resp.content)


def _ser(start, end):
    return {"start": start.isoformat(), "end": end.isoformat()}


@pytest.mark.django_db
def test_U217_BB_01(ev, user, room):
    AvailabilityFactory(event=ev, room=room, start=at(8), end=at(17))
    slot, sub = _talk(ev, room, at(10), at(10, 30))
    speaker = SpeakerFactory(event=ev)
    sub.speakers.add(speaker)
    AvailabilityFactory(event=ev, person=speaker, start=at(9), end=at(11))
    status, data = _avails(ev, user)
    assert status == 200
    assert data == {"rooms": {str(room.pk): [_ser(at(8), at(17))]}, "talks": {str(slot.pk): [_ser(at(9), at(11))]}}


@pytest.mark.django_db
def test_U217_BB_02(ev, user, room):
    assert _avails(ev, user) == (200, {"talks": {}, "rooms": {str(room.pk): []}})


@pytest.mark.django_db
def test_U217_BB_03(ev, user, room):
    hidden = RoomFactory(event=ev, hidden=True)
    rooms = _avails(ev, user)[1]["rooms"]
    assert str(room.pk) in rooms and str(hidden.pk) not in rooms


@pytest.mark.django_db
def test_U217_BB_04(ev, user):
    assert _avails(ev, user) == (200, {"talks": {}, "rooms": {}})


@pytest.mark.django_db
def test_U217_BB_05(ev, user, room):
    AvailabilityFactory(event=ev, room=room, start=at(8), end=at(10))
    AvailabilityFactory(event=ev, room=room, start=at(12), end=at(14))
    data = _avails(ev, user)[1]
    assert data["rooms"] == {str(room.pk): [_ser(at(8), at(10)), _ser(at(12), at(14))]}


# ---------------------------- TalkUpdate.patch ----------------------------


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


# ---------------------------- RoomHide.perform_action ----------------------------


def _hide(ev, user, room):
    request = build_request(ev, user, method="post")
    resp = make_view(RoomHide, request, event=ev.slug, pk=room.pk).post(request)
    room.refresh_from_db()
    logs = ActivityLog.objects.filter(action_type__endswith=".hide", object_id=room.pk, person=user, is_orga_action=True)
    return request, resp, logs.count()


@pytest.mark.django_db
@pytest.mark.parametrize("hidden", [False, True], ids=["U294-BB-01", "U294-BB-02"])
def test_room_hide(ev, user, hidden):
    room = RoomFactory(event=ev, hidden=hidden)
    request, resp, n_logs = _hide(ev, user, room)
    assert room.hidden is True and n_logs == 1
    assert msgs(request) == [("success", "The room has been hidden.")]
    assert resp.status_code == 302 and resp.url == ev.orga_urls.room_settings


@pytest.mark.django_db
def test_U294_BB_03(ev, user, room):
    _talk(ev, room, at(9), at(9, 30))
    request, resp, n_logs = _hide(ev, user, room)
    assert room.hidden is False and n_logs == 0
    assert msgs(request) == [("error", str(ROOM_IN_USE_ERROR))]
