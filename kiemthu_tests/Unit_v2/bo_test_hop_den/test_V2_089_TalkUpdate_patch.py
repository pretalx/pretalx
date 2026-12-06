"""V2-089 (TalkUpdate.patch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, request, event, pk] → talk (wip slot theo pk), data['start'], data['room'] / talk.room, data['end'] / data['duration'], Input [self, request, event, pk] → talk.submission, data['title'] (với break), event.cfp.request_availabilities
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import json
from types import SimpleNamespace

import pytest
from django.http import Http404
from django.test import RequestFactory
from i18nfield.strings import LazyI18nString

from pretalx.orga.views.schedule import TalkUpdate

_rf = RequestFactory()
UTC = dt.timezone.utc
V = "pretalx.orga.views.schedule."


def at(h, m=0):
    return dt.datetime(2026, 12, 10, h, m, tzinfo=UTC)


class _FakeRoomQuery:
    def __init__(self, rooms):
        self._rooms = list(rooms)

    def visible(self):
        return _FakeRoomQuery([r for r in self._rooms if not r.hidden])

    def filter(self, pk=None, **kwargs):
        return _FakeRoomQuery([r for r in self._rooms if r.pk == pk])

    def first(self):
        return self._rooms[0] if self._rooms else None


class _FakeTalkQuery:
    def __init__(self, talks):
        self._talks = list(talks)

    def with_display_data(self):
        return self

    def with_sorted_speakers(self):
        return self

    def filter(self, pk=None, **kwargs):
        return _FakeTalkQuery([t for t in self._talks if t.pk == pk])

    def first(self):
        return self._talks[0] if self._talks else None


class _FakeTalkSlot:
    def __init__(
        self,
        *,
        pk,
        schedule,
        submission=None,
        room=None,
        start=None,
        end=None,
        description="",
        slot_type="talk",
    ):
        self.pk = pk
        self.id = pk
        self.schedule = schedule
        self.submission = submission
        self.room = room
        self.start = start
        self.end = end
        self.description = (
            description if isinstance(description, LazyI18nString) else LazyI18nString(description)
        )
        self.slot_type = slot_type
        self.updated = dt.datetime(2026, 12, 10, 0, 0, tzinfo=UTC)

    @property
    def room_id(self):
        return self.room.pk if self.room else None

    @property
    def duration(self):
        if self.start and self.end:
            return int((self.end - self.start).total_seconds() // 60)
        return self.submission.get_duration() if self.submission else None

    @property
    def local_start(self):
        return self.start

    @property
    def local_end(self):
        return self.end

    def save(self, update_fields=None):
        return None


class _FakeSchedule:
    def __init__(self, pk=1):
        self.pk = pk
        self._talks = []

    @property
    def talks(self):
        return _FakeTalkQuery(self._talks)


class _FakeEvent:
    def __init__(self, slug="conf"):
        self.slug = slug
        self.cfp = SimpleNamespace(request_availabilities=True)
        self.wip_schedule = _FakeSchedule(pk=1)
        self._rooms = []
        self._next_pk = 1

    @property
    def rooms(self):
        return _FakeRoomQuery(self._rooms)

    def next_pk(self):
        pk = self._next_pk
        self._next_pk += 1
        return pk


def _add_room(ev, *, hidden=False):
    room = SimpleNamespace(pk=ev.next_pk(), event=ev, hidden=hidden, name="Room")
    ev._rooms.append(room)
    return room


@pytest.fixture
def ev():
    return _FakeEvent()


@pytest.fixture
def user():
    return SimpleNamespace(pk=1, is_authenticated=True)


@pytest.fixture
def room(ev):
    return _add_room(ev)


@pytest.fixture
def task(mocker):
    return mocker.patch(V + "task_update_unreleased_schedule_changes")


@pytest.fixture(autouse=True)
def warn_spy(mocker):
    return mocker.patch(V + "get_talk_warnings", return_value=[])


def _break(ev, room=None, start=None, end=None, description="Coffee"):
    slot = _FakeTalkSlot(
        pk=ev.next_pk(),
        schedule=ev.wip_schedule,
        submission=None,
        room=room,
        start=start,
        end=end,
        description=description,
        slot_type="break",
    )
    ev.wip_schedule._talks.append(slot)
    return slot


def _talk(ev, room=None, start=None, end=None, title="Talk", **sub_kwargs):
    sub = SimpleNamespace(
        pk=ev.next_pk(),
        title=title,
        sorted_speakers=[],
        submission_type=SimpleNamespace(name="Talk", default_duration=30),
        track=None,
        state="confirmed",
        description="",
        abstract="",
        notes="",
        duration=30,
        content_locale="en",
        do_not_record=False,
        orga_urls=SimpleNamespace(base="/orga/sub/1/"),
        get_duration=lambda: 30,
        **sub_kwargs,
    )
    slot = _FakeTalkSlot(
        pk=ev.next_pk(),
        schedule=ev.wip_schedule,
        submission=sub,
        room=room,
        start=start,
        end=end,
    )
    ev.wip_schedule._talks.append(slot)
    return slot, sub


def _patch(ev, user, pk, body):
    request = _rf.patch("/", data=json.dumps(body), content_type="application/json")
    request.event = ev
    request.user = user
    view = TalkUpdate()
    view.request = request
    view.kwargs = {"event": ev.slug, "pk": pk}
    resp = view.patch(request, event=ev.slug, pk=pk)
    return resp, json.loads(resp.content)


def _availabilities(ev, on):
    ev.cfp.request_availabilities = on


def test_V2_089_BB_01(ev, user, room, task, warn_spy):
    _availabilities(ev, True)
    slot, sub = _talk(ev, room, at(9), at(9, 30), title="ABC")
    r3 = _add_room(ev)
    resp, data = _patch(
        ev,
        user,
        slot.pk,
        {"start": "2026-12-10T11:00:00+01:00", "room": r3.pk, "title": "X"},
    )
    assert slot.room_id == r3.pk and slot.start == at(10)
    assert data["title"] == "ABC" and data["room"] == r3.pk and isinstance(data["warnings"], list)
    assert warn_spy.call_args.kwargs["with_speakers"] is True
    assert resp.status_code == 200 and task.apply_async.called


def test_V2_089_BB_02(ev, user, room, task, warn_spy):
    _availabilities(ev, False)
    brk = _break(ev, room, at(9), at(9, 30))
    resp, data = _patch(
        ev,
        user,
        brk.pk,
        {"start": "2026-12-10T15:00:00+01:00", "duration": "45", "title": "Lunch"},
    )
    assert brk.room_id == room.pk and brk.start == at(14) and brk.end == at(14, 45)
    assert str(brk.description) == "Lunch" and data["title"] == "Lunch"
    assert warn_spy.call_args.kwargs["with_speakers"] is False and resp.status_code == 200


def test_V2_089_BB_03(ev, user, room, task):
    brk = _break(ev, room, at(9), at(9, 30))
    body = {"start": "2026-12-10T15:00:00+01:00", "end": "2026-12-10T16:00:00+01:00", "title": ""}
    resp, data = _patch(ev, user, brk.pk, body)
    assert (brk.start, brk.end) == (at(14), at(15)) and str(brk.description) == "Coffee"
    assert resp.status_code == 200 and data["title"] == "Coffee"


def test_V2_089_BB_04(ev, user, room, task):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, data = _patch(ev, user, slot.pk, {})
    assert slot.start is None and slot.room_id is None
    assert resp.status_code == 200 and data["start"] is None and task.apply_async.called


# NGHI LỖI: không kiểm tra talk None -> AttributeError
def test_V2_089_BB_05(ev, user, room, task):
    _talk(ev, room, at(9), at(9, 30))
    with pytest.raises(Http404):
        _patch(ev, user, 99999, {"start": "2026-12-10T12:00:00+01:00"})


@pytest.mark.parametrize(
    "body",
    [{"start": "abc"}, {"start": "2026-12-10T12:00:00+01:00", "duration": "x"}],
    ids=["V2-089-BB-06", "V2-089-BB-09"],
)
# NGHI LỖI: không validate đầu vào -> ValueError/500 thay vì 400
def test_talkupdate_bad_input(ev, user, room, task, body):
    slot, _ = _talk(ev, room, at(9), at(9, 30))
    resp, _ = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400


@pytest.mark.parametrize("hidden", [False, True], ids=["V2-089-BB-07", "V2-089-BB-08"])
def test_talkupdate_room_unavailable(ev, user, room, task, hidden):
    slot, _ = _talk(ev, None if not hidden else room, at(9), at(9, 30))
    body = {"start": "2026-12-10T12:00:00+01:00"}
    if hidden:
        body["room"] = _add_room(ev, hidden=True).pk
    resp, data = _patch(ev, user, slot.pk, body)
    assert resp.status_code == 400 and data == {"error": "Room unavailable."}
    assert slot.start == at(9)
