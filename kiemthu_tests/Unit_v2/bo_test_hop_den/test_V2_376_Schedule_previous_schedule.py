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
from types import SimpleNamespace

import pytest

from pretalx.schedule.models.schedule import Schedule

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

T1 = dt.datetime(2026, 6, 1, 12, 0, tzinfo=dt.UTC)

T2 = dt.datetime(2026, 6, 2, 12, 0, tzinfo=dt.UTC)

SEC = dt.timedelta(seconds=1)


class _StubScheduleQuerySet:
    def __init__(self, schedules):
        self._schedules = list(schedules)

    def exclude(self, *, pk):
        return _StubScheduleQuerySet([s for s in self._schedules if s.pk != pk])

    def filter(self, *, published__lt):
        return _StubScheduleQuerySet(
            [
                s
                for s in self._schedules
                if s.published is not None and s.published < published__lt
            ]
        )

    def order_by(self, field):
        if field == "-published":
            ordered = sorted(
                self._schedules,
                key=lambda s: (
                    s.published is not None,
                    s.published or dt.datetime.min.replace(tzinfo=dt.UTC),
                ),
                reverse=True,
            )
            return _StubScheduleQuerySet(ordered)
        raise ValueError(f"Unsupported order_by field: {field}")

    def first(self):
        return self._schedules[0] if self._schedules else None


def _make_schedules(monkeypatch, specs):
    schedules = []
    event = SimpleNamespace()
    for pk, version, published in specs:
        sched = object.__new__(Schedule)
        sched.pk = pk
        sched.version = version
        sched.published = published
        sched._fake_event = event
        schedules.append(sched)
    event.schedules = _StubScheduleQuerySet(schedules)
    monkeypatch.setattr(Schedule, "event", property(lambda self: self._fake_event))
    return schedules


def test_V2_376_BB_01(monkeypatch):
    _v1, v2, wip = _make_schedules(
        monkeypatch,
        [(1, "v1", T1), (2, "v2", T2), (3, None, None)],
    )
    assert wip.previous_schedule == v2


def test_V2_376_BB_02(monkeypatch):
    v1, _wip = _make_schedules(
        monkeypatch,
        [(1, "v1", T1), (2, None, None)],
    )
    assert v1.previous_schedule is None


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "v1_published, expected_v1",
    [(T2, False), (T2 - SEC, True), (T2 + SEC, False)],
    ids=["V2-376-BB-03", "V2-376-BB-04", "V2-376-BB-05"],
)
def test_previous_schedule_other_published_boundary(monkeypatch, v1_published, expected_v1):
    v1, v2 = _make_schedules(
        monkeypatch,
        [(1, "v1", v1_published), (2, "v2", T2)],
    )
    assert v2.previous_schedule == (v1 if expected_v1 else None)


@pytest.mark.parametrize(
    "v2_published, expected_v1",
    [(T1 - SEC, False), (T1, False), (T1 + SEC, True)],
    ids=["V2-376-BB-06", "V2-376-BB-07", "V2-376-BB-08"],
)
def test_previous_schedule_self_published_boundary(monkeypatch, v2_published, expected_v1):
    v1, v2 = _make_schedules(
        monkeypatch,
        [(1, "v1", T1), (2, "v2", v2_published)],
    )
    assert v2.previous_schedule == (v1 if expected_v1 else None)
