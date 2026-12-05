"""V2-092 (merged_speaker_availabilities) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: số speaker có availability (speaker_sets) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U174 (merged_speaker_availabilities) — Bộ test Biên & Cận biên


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
def test_U174_BB_04():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp)
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    assert merged_speaker_availabilities(event.wip_schedule)[slot.id] == []


@pytest.mark.django_db
def test_U174_BB_05():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp)
    Availability.objects.create(event=event, person=sp, start=_dt(10), end=_dt(12))
    Availability.objects.create(event=event, person=sp, start=_dt(11), end=_dt(13))
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    res = merged_speaker_availabilities(event.wip_schedule)[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(10), _dt(13))]


@pytest.mark.django_db
def test_U174_BB_06():
    event = EventFactory(date_from=dt.date(2026, 6, 10), date_to=dt.date(2026, 6, 12))
    sp_a = SpeakerFactory(event=event)
    sp_b = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp_a, sp_b)
    Availability.objects.create(event=event, person=sp_a, start=_dt(10), end=_dt(14))
    Availability.objects.create(event=event, person=sp_b, start=_dt(12), end=_dt(16))
    slot = TalkSlotFactory(schedule=event.wip_schedule, submission=sub)
    res = merged_speaker_availabilities(event.wip_schedule)[slot.id]
    assert [(a.start, a.end) for a in res] == [(_dt(12), _dt(14))]
