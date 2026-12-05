"""V2-092 (merged_speaker_availabilities) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: số speaker có availability (speaker_sets), talk.submission, availability.person (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U174 (merged_speaker_availabilities) — Bộ test Phân hoạch
import datetime as dt
import pytest
from pretalx.schedule.domain.availability import merged_speaker_availabilities
from pretalx.schedule.models import Availability
from tests.factories import (
    EventFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


def _dt(h, m=0):
    return dt.datetime(2026, 6, 10, h, m, tzinfo=dt.timezone.utc)


@pytest.mark.django_db
def test_U174_BB_01():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp_a = SpeakerFactory(event=event)
    sp_b = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp_a, sp_b)
    room = RoomFactory(event=event)
    Availability.objects.create(event=event, person=sp_a, start=_dt(10), end=_dt(12))
    Availability.objects.create(event=event, room=room, start=_dt(8), end=_dt(20))
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub, room=room)
    res = merged_speaker_availabilities(event.wip_schedule)
    assert [(a.start, a.end) for a in res[slot.id]] == [(_dt(10), _dt(12))]


@pytest.mark.django_db
def test_U174_BB_02():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp_a = SpeakerFactory(event=event)
    sp_b = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp_a, sp_b)
    Availability.objects.create(event=event, person=sp_a, start=_dt(10), end=_dt(11))
    Availability.objects.create(event=event, person=sp_b, start=_dt(12), end=_dt(13))
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    assert merged_speaker_availabilities(event.wip_schedule)[slot.id] == []


@pytest.mark.django_db
def test_U174_BB_03():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sub = SubmissionFactory(event=event, state="confirmed")
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    brk = TalkSlotFactory(schedule=event.wip_schedule, submission=None, room=None)
    res = merged_speaker_availabilities(event.wip_schedule)
    assert slot.id in res
    assert brk.id not in res
