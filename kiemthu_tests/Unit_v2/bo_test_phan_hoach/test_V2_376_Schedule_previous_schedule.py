"""V2-376 (Schedule.previous_schedule) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: self.published, các schedule khác của event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U387 (Schedule.previous_schedule) — Bộ test Phân hoạch
import datetime as dt
import pytest
from tests.factories import EventFactory, ScheduleFactory


T1 = dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)

T2 = dt.datetime(2026, 6, 2, 12, 0, tzinfo=dt.UTC)

SEC = dt.timedelta(seconds=1)


@pytest.mark.django_db
def test_U387_BB_01():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1", published=T1)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert event.wip_schedule.previous_schedule == v2


@pytest.mark.django_db
def test_U387_BB_02():
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=T1)
    event.wip_schedule  # noqa: B018 -- ensure WIP exists
    assert v1.previous_schedule is None
