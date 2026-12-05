"""V2-008 (ScheduleData.data) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: số ngày event (date_to - date_from + 1), talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from), ngày của talk so với khoảng event, self.with_accepted, self.talks_filter, with_resources / with_tags / flag attendee_signup, talk.start / talk.room, talk.submission & with_breaks, room.position (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U014 (ScheduleData.data) — Bộ test Phân hoạch
import datetime as dt
from zoneinfo import ZoneInfo
import pytest
from django.db.models import Q
from pretalx.schedule.enums import SlotType
from pretalx.schedule.interfaces.exporters import FrabJsonExporter, ScheduleData
from tests.factories import (
    EventFactory,
    ProfilePictureFactory,
    ResourceFactory,
    RoomFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
    TrackFactory,
)


BERLIN = ZoneInfo("Europe/Berlin")

def B(day, h, m=0, s=0):
    return dt.datetime(2026, 6, day, h, m, s, tzinfo=BERLIN)

def _event(date_to=12, **kwargs):
    return EventFactory(
        timezone="Europe/Berlin",
        date_from=dt.date(2026, 6, 10),
        date_to=dt.date(2026, 6, date_to),
        **kwargs,
    )

def _slot(event, room, start, end=None, schedule=None, submission="new", **kwargs):
    if submission == "new":
        submission = SubmissionFactory(event=event, state="confirmed")
    return TalkSlotFactory(
        schedule=schedule or event.wip_schedule,
        submission=submission,
        room=room,
        start=start,
        end=end or (start + dt.timedelta(hours=1) if start else None),
        **kwargs,
    )

def _days(data):
    return [
        (day["index"], [(r["id"], [t.pk for t in r["talks"]]) for r in day["rooms"]])
        for day in data
    ]

def _day_index_of(data, slot):
    for day in data:
        for room in day["rooms"]:
            if slot in room["talks"]:
                return day["index"]
    return None

def _set_avatar_field(event, visibility):
    event.cfp.fields["avatar"] = {"visibility": visibility}
    event.cfp.save()

def _frab_talk(event, room, speaker, **sub_kwargs):
    schedule = ScheduleFactory(event=event, version="v1")
    sub = SubmissionFactory(event=event, state="confirmed", **sub_kwargs)
    sub.speakers.add(speaker)
    slot = _slot(event, room, B(10, 10), B(10, 10, 30), schedule=schedule, submission=sub)
    return schedule, sub, slot

def _only_talk(data):
    rooms = [r for day in data["conference"]["days"] for r in day["rooms"].values() if r]
    return rooms[0][0]


@pytest.mark.django_db
def test_U014_BB_01():
    event = _event(feature_flags={"attendee_signup": True})
    room_a = RoomFactory(event=event, id=5, position=2, name="A")
    room_b = RoomFactory(event=event, id=1, position=None, name="B")
    t1 = _slot(event, room_a, B(10, 10), B(10, 11))
    t2 = _slot(event, room_b, B(10, 14), B(10, 15))
    _slot(event, room_a, B(10, 12), is_visible=False)
    exporter = ScheduleData(event.wip_schedule, with_accepted=False, with_tags=True)
    exporter.with_resources = True
    data = list(exporter.data)
    assert [d["index"] for d in data] == [1, 2, 3]
    assert _days(data)[0] == (1, [(room_b.id, [t2.pk]), (room_a.id, [t1.pk])])
    assert data[0]["first_start"] == B(10, 10)
    assert data[0]["last_end"] == B(10, 15)


@pytest.mark.django_db
def test_U014_BB_02():
    event = _event(feature_flags={"attendee_signup": False})
    r1 = RoomFactory(event=event, position=None)
    r2 = RoomFactory(event=event)
    h = _slot(event, r1, B(10, 10), is_visible=False)
    brk = _slot(event, r1, B(10, 12), submission=None, slot_type=SlotType.BREAK)
    t3 = _slot(event, r1, B(11, 2, 59))
    _slot(event, r2, B(10, 10))
    exporter = ScheduleData(
        event.wip_schedule,
        with_accepted=True,
        with_breaks=True,
        with_tags=False,
        talks_filter=Q(room=r1),
    )
    data = list(exporter.data)
    assert _days(data)[0] == (1, [(r1.id, [h.pk, brk.pk, t3.pk])])
    assert all(day["rooms"] == [] for day in data[1:])


@pytest.mark.django_db
def test_U014_BB_03():
    event = _event(date_to=10)
    talk = _slot(event, RoomFactory(event=event), B(10, 1))
    data = list(ScheduleData(event.wip_schedule).data)
    assert [d["index"] for d in data] == [1]
    assert _day_index_of(data, talk) == 1


@pytest.mark.django_db
@pytest.mark.parametrize(
    "case",
    ["no_start", "no_room", "break_without_flag"],
    ids=["U014-BB-04", "U014-BB-05", "U014-BB-06"],
)
def test_schedule_data_skips_slot(case):
    event = _event()
    room = RoomFactory(event=event)
    if case == "no_start":
        slot = _slot(event, room, None)
    elif case == "no_room":
        slot = _slot(event, None, B(10, 10))
    else:
        slot = _slot(event, room, B(10, 12), submission=None, slot_type=SlotType.BREAK)
    data = list(ScheduleData(event.wip_schedule, with_breaks=False).data)
    assert _day_index_of(data, slot) is None
