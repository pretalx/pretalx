# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-389` (`ReviewPhase.clean`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm bắt đầu (`self.start`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-01 12:00:00 UTC` | so với `self.end = 2026-06-05 12:00:00 UTC`: `2026-06-05 11:59:59 UTC` (`B - 1 giây`), `2026-06-05 12:00:00 UTC` (`B`), `2026-06-05 12:00:01 UTC` (`B + 1 giây`) |
| Thời điểm kết thúc (`self.end`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-05 12:00:00 UTC` | so với `self.start = 2026-06-01 12:00:00 UTC`: `2026-06-01 11:59:59 UTC` (`B - 1 giây`), `2026-06-01 12:00:00 UTC` (`B`), `2026-06-01 12:00:01 UTC` (`B + 1 giây`) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm bắt đầu (`self.start`) | P1: `None`; P2: ngày giờ với `start <= end` (hoặc `end is None`) | I1: ngày giờ với `start > end` (khi `end` khác `None`) |
| Thời điểm kết thúc (`self.end`) | P1: `None`; P2: ngày giờ với `end >= start` (hoặc `start is None`) | I1: ngày giờ với `end < start` (khi `start` khác `None`) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-389-BB-01` | Phân hoạch | self.start: P1; self.end: P1 | super().clean được stub | start=None, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-02` | Phân hoạch | self.start: P2; self.end: P1 | super().clean được stub | start=2026-06-01 12:00:00, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-03` | Phân hoạch | self.start: P1; self.end: P2 | super().clean được stub | start=None, end=2026-06-02 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-04` | Phân hoạch | self.start: P2; self.end: P2 | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-05` | Phân hoạch | self.start: I1; self.end: I1 | super().clean được stub | start=2026-06-05 12:00:00, end=2026-06-01 12:00:00 | ValidationError tại trường "end" với thông báo "The end of a phase has to be after its start." | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-06` | Biên | self.end = B (2026-06-01 12:00:00 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-07` | Cận biên | self.end = B - 1 giây (2026-06-01 11:59:59 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 11:59:59 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-08` | Cận biên | self.end = B + 1 giây (2026-06-01 12:00:01 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 12:00:01 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-09` | Cận biên | self.start = B - 1 giây (2026-06-05 11:59:59 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 11:59:59, end=2026-06-05 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-10` | Biên | self.start = B (2026-06-05 12:00:00 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-11` | Cận biên | self.start = B + 1 giây (2026-06-05 12:00:01 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 12:00:01, end=2026-06-05 12:00:00 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py
"""V2-389 (ReviewPhase.clean) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Thời điểm bắt đầu (self.start): Ngày giờ (ε = 1 giây), nom = 2026-06-01 12:00:00 UTC, biên quanh self.end = 2026-06-05 12:00:00 UTC (B - 1 giây, B, B + 1 giây)
    * Thời điểm kết thúc (self.end): Ngày giờ (ε = 1 giây), nom = 2026-06-05 12:00:00 UTC, biên quanh self.start = 2026-06-01 12:00:00 UTC (B - 1 giây, B, B + 1 giây)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.review import ReviewPhase

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def _make_phase(start, end):
    return ReviewPhase(start=start, end=end)


def test_V2_389_BB_01_start_and_end_none(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = _make_phase(None, None)

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_02_only_start_set(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = _make_phase(datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc), None)

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_03_only_end_set(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = _make_phase(None, datetime(2026, 6, 2, 12, 0, 0, tzinfo=timezone.utc))

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_04_start_before_end_valid(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = _make_phase(
        datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 6, 5, 12, 0, 0, tzinfo=timezone.utc),
    )

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_05_start_after_end_raises_validation_error(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = _make_phase(
        datetime(2026, 6, 5, 12, 0, 0, tzinfo=timezone.utc),
        datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc),
    )

    with pytest.raises(ValidationError) as exc_info:
        phase.clean()

    assert "end" in exc_info.value.message_dict
    assert exc_info.value.message_dict["end"] == [
        "The end of a phase has to be after its start."
    ]
    super_clean.assert_called_once_with()


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_389_BB_06_boundary_end_equals_start(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    ts = datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc)
    phase = ReviewPhase(start=ts, end=ts)

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_07_near_boundary_end_minus_1_second(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc),
        end=datetime(2026, 6, 1, 11, 59, 59, tzinfo=timezone.utc),
    )

    with pytest.raises(ValidationError) as exc_info:
        phase.clean()

    assert "end" in exc_info.value.message_dict
    super_clean.assert_called_once_with()


def test_V2_389_BB_08_near_boundary_end_plus_1_second(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 1, 12, 0, 0, tzinfo=timezone.utc),
        end=datetime(2026, 6, 1, 12, 0, 1, tzinfo=timezone.utc),
    )

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_09_near_boundary_start_equals_end_minus_1_second(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 5, 11, 59, 59, tzinfo=timezone.utc),
        end=datetime(2026, 6, 5, 12, 0, 0, tzinfo=timezone.utc),
    )

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_10_boundary_start_equals_end(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    ts = datetime(2026, 6, 5, 12, 0, 0, tzinfo=timezone.utc)
    phase = ReviewPhase(start=ts, end=ts)

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_BB_11_near_boundary_start_equals_end_plus_1_second(monkeypatch):
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 5, 12, 0, 1, tzinfo=timezone.utc),
        end=datetime(2026, 6, 5, 12, 0, 0, tzinfo=timezone.utc),
    )

    with pytest.raises(ValidationError) as exc_info:
        phase.clean()

    assert "end" in exc_info.value.message_dict
    super_clean.assert_called_once_with()
```
