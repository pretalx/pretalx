# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-376` (`Schedule.previous_schedule`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/schedule/models/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm phát hành lịch hiện tại (`self.published`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-02 12:00:00 UTC` | so với lịch khác tại `2026-06-01 12:00:00 UTC`: `2026-06-01 11:59:59 UTC` (`B - 1 giây`), `2026-06-01 12:00:00 UTC` (`B`), `2026-06-01 12:00:01 UTC` (`B + 1 giây`) |
| Thời điểm phát hành lịch khác (`other.published`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-01 12:00:00 UTC` | so với lịch hiện tại tại `2026-06-02 12:00:00 UTC`: `2026-06-02 11:59:59 UTC` (`B - 1 giây`), `2026-06-02 12:00:00 UTC` (`B`), `2026-06-02 12:00:01 UTC` (`B + 1 giây`) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm phát hành lịch hiện tại (`self.published`) | P1: `None` (lịch nháp WIP); P2: có ngày giờ phát hành | — |
| Các lịch khác của sự kiện (`other.published`) | P1: có lịch phát hành trước; P2: không có lịch phát hành trước | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-376-BB-01` | Phân hoạch | self.published: P1; others: P1 | v1 (t1), v2 (t2>t1), WIP | wip.previous_schedule | v2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-02` | Phân hoạch | self.published: P2; others: P2 | v1 là bản đầu tiên (chỉ có thêm WIP) | v1.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-03` | Biên | other.published = B (2026-06-02 12:00:00 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-04` | Cận biên | other.published = B - 1 giây (2026-06-02 11:59:59 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-05` | Cận biên | other.published = B + 1 giây (2026-06-02 12:00:01 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published + 1s | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-06` | Cận biên | self.published = B - 1 giây (2026-06-01 11:59:59 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published - 1s | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-07` | Biên | self.published = B (2026-06-01 12:00:00 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-08` | Cận biên | self.published = B + 1 giây (2026-06-01 12:00:01 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published + 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py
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
```
