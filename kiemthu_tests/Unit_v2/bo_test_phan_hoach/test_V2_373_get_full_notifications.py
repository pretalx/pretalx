"""V2-373 (get_full_notifications) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: event.current_schedule, speaker (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U302 (get_full_notifications) — Bộ test Phân hoạch
import pytest
from pretalx.schedule.domain.notifications import get_full_notifications
from tests.factories import (
    EventFactory,
    RoomFactory,
    ScheduleFactory,
    SpeakerFactory,
    SubmissionFactory,
    TalkSlotFactory,
)


@pytest.mark.django_db
def test_U302_BB_01():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    other = SpeakerFactory(event=event)
    sub_a = SubmissionFactory(event=event, state="confirmed")
    sub_a.speakers.add(sp)
    sub_b = SubmissionFactory(event=event, state="confirmed")
    sub_b.speakers.add(other)
    v1 = ScheduleFactory(event=event, version="v1")
    room = RoomFactory(event=event)
    sa = TalkSlotFactory(schedule=v1, submission=sub_a, room=room, start=event.datetime_from, is_visible=True)
    TalkSlotFactory(schedule=v1, submission=sub_b, room=room, start=event.datetime_from, is_visible=True)
    res = get_full_notifications(sp, event)
    assert list(res["create"]) == [sa]
    assert res["update"] == []


@pytest.mark.django_db
def test_U302_BB_02():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    sub = SubmissionFactory(event=event, state="confirmed")
    sub.speakers.add(sp)
    ScheduleFactory(event=event, version="v1")
    TalkSlotFactory(schedule=event.wip_schedule, submission=sub, room=RoomFactory(event=event), start=event.datetime_from, is_visible=True)
    res = get_full_notifications(sp, event)
    assert list(res["create"]) == []
    assert res["update"] == []


@pytest.mark.django_db
def test_U302_BB_03():
    event = EventFactory()
    sp = SpeakerFactory(event=event)
    assert get_full_notifications(sp, event) == {"create": [], "update": []}


@pytest.mark.django_db
def test_U302_BB_04():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1")
    assert get_full_notifications(None, event) == {"create": [], "update": []}
