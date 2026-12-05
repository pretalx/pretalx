"""V2-389 (ReviewPhase.clean) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.start`, `self.end` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.review import ReviewPhase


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


def test_V2_389_BB_04_start_before_end(monkeypatch):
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
