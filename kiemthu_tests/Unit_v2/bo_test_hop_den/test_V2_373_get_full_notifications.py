"""V2-373 (get_full_notifications) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event.current_schedule, speaker
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
