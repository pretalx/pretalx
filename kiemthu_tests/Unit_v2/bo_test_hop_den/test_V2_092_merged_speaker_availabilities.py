"""V2-092 (merged_speaker_availabilities) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số speaker có availability (speaker_sets)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): talk.submission, availability.person
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
