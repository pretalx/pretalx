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
