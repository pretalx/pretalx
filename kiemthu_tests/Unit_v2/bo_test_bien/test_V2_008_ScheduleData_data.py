"""V2-008 (ScheduleData.data) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: số ngày event (date_to - date_from + 1), talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from), ngày của talk so với khoảng event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U014 (ScheduleData.data) — Bộ test Biên & Cận biên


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
def test_U014_BB_07():
    event = _event()
    data = list(ScheduleData(event.wip_schedule).data)
    assert [d["index"] for d in data] == [1, 2, 3]
    assert data[0]["start"] == B(10, 4)
    assert data[0]["end"] == B(11, 3, 59)
    assert data[0]["rooms"] == []
    assert data[0]["first_start"] is None and data[0]["last_end"] is None


@pytest.mark.django_db
@pytest.mark.parametrize('date_to, indexes', [(10, [1]), (11, [1, 2])], ids=['U014-BB-08', 'U014-BB-12'])
def test_schedule_data_day_count(date_to, indexes):
    event = _event(date_to=date_to)
    assert [d["index"] for d in ScheduleData(event.wip_schedule).data] == indexes


@pytest.mark.django_db
@pytest.mark.parametrize('start, expected_index', [pytest.param(B(11, 3, 0), 1, marks=pytest.mark.xfail(reason='NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00 rơi vào ngày sau', strict=True)), (B(10, 10), 1), (B(12, 10), 3), (B(11, 2, 59), 1), pytest.param(B(11, 3, 1), 1, marks=pytest.mark.xfail(reason='NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:01 rơi vào ngày sau', strict=True)), (B(9, 10), None), (B(13, 10), None)], ids=['U014-BB-09', 'U014-BB-10', 'U014-BB-11', 'U014-BB-13', 'U014-BB-14', 'U014-BB-15', 'U014-BB-16'])
def test_schedule_data_day_assignment(start, expected_index):
    event = _event()
    talk = _slot(event, RoomFactory(event=event), start)
    assert _day_index_of(ScheduleData(event.wip_schedule).data, talk) == expected_index
