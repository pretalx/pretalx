"""V2-389 (ReviewPhase.clean) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.start`, `self.end` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.review import ReviewPhase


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
