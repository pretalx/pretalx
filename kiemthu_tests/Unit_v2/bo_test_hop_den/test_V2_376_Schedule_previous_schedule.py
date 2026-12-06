"""V2-376 (Schedule.previous_schedule) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Thời điểm phát hành lịch hiện tại (self.published): Ngày giờ (ε = 1 giây), nom = 2026-06-02 12:00:00 UTC, biên quanh mốc 2026-06-01 12:00:00 UTC (B - 1 giây, B, B + 1 giây)
    * Thời điểm phát hành lịch khác (other.published): Ngày giờ (ε = 1 giây), nom = 2026-06-01 12:00:00 UTC, biên quanh mốc 2026-06-02 12:00:00 UTC (B - 1 giây, B, B + 1 giây)
  - Biến phân hoạch tương đương: các lịch khác của sự kiện
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
import pytest
from tests.factories import EventFactory, ScheduleFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

T1 = dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)

T2 = dt.datetime(2026, 6, 2, 12, 0, tzinfo=dt.UTC)

SEC = dt.timedelta(seconds=1)

@pytest.mark.django_db
def test_V2_376_BB_01():
    event = EventFactory()
    ScheduleFactory(event=event, version="v1", published=T1)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert event.wip_schedule.previous_schedule == v2

@pytest.mark.django_db
def test_V2_376_BB_02():
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=T1)
    event.wip_schedule  # noqa: B018 -- ensure WIP exists
    assert v1.previous_schedule is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
@pytest.mark.parametrize(
    "v1_published, expected_v1",
    [(T2, False), (T2 - SEC, True), (T2 + SEC, False)],
    ids=["V2-376-BB-03", "V2-376-BB-04", "V2-376-BB-05"],
)
def test_previous_schedule_other_published_boundary(v1_published, expected_v1):
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=v1_published)
    v2 = ScheduleFactory(event=event, version="v2", published=T2)
    assert v2.previous_schedule == (v1 if expected_v1 else None)

@pytest.mark.django_db
@pytest.mark.parametrize(
    "v2_published, expected_v1",
    [(T1 - SEC, False), (T1, False), (T1 + SEC, True)],
    ids=["V2-376-BB-06", "V2-376-BB-07", "V2-376-BB-08"],
)
def test_previous_schedule_self_published_boundary(v2_published, expected_v1):
    event = EventFactory()
    v1 = ScheduleFactory(event=event, version="v1", published=T1)
    v2 = ScheduleFactory(event=event, version="v2", published=v2_published)
    assert v2.previous_schedule == (v1 if expected_v1 else None)
