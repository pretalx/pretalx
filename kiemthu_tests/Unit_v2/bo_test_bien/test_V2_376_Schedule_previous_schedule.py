"""V2-376 (Schedule.previous_schedule) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: self.published (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U387 (Schedule.previous_schedule) — Bộ test Biên & Cận biên


import datetime as dt


import pytest


from tests.factories import EventFactory, ScheduleFactory


T1 = dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)


T2 = dt.datetime(2026, 6, 2, 12, 0, tzinfo=dt.UTC)


SEC = dt.timedelta(seconds=1)


@pytest.mark.django_db
@pytest.mark.parametrize('v1_published, expected_v1', [(T2, False), (T2 - SEC, True), (T2 + SEC, False)], ids=['U387-BB-03', 'U387-BB-04', 'U387-BB-05'])
def test_previous_schedule_boundary(v1_published, expected_v1):
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=v1_published)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert v2.previous_schedule == (v1 if expected_v1 else None)
