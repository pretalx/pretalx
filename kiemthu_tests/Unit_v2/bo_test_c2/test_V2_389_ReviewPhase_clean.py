from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest
from django.core.exceptions import ValidationError

from pretalx.common.models.mixins import PretalxModel
from pretalx.submission.models.review import ReviewPhase


def test_V2_389_C2_L268_true_start_after_end(monkeypatch):
    """Phủ nhánh L268->L269 (Đúng): self.start và self.end đều có giá trị và start > end."""
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 2, 0, 0, 0, tzinfo=timezone.utc),
        end=datetime(2026, 6, 1, 0, 0, 0, tzinfo=timezone.utc),
    )

    with pytest.raises(ValidationError) as exc_info:
        phase.clean()

    assert "end" in exc_info.value.message_dict
    super_clean.assert_called_once_with()


def test_V2_389_C2_L268_false_start_before_or_equal_end(monkeypatch):
    """Phủ nhánh L268->thoát hàm (Sai): start <= end."""
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(
        start=datetime(2026, 6, 1, 0, 0, 0, tzinfo=timezone.utc),
        end=datetime(2026, 6, 2, 0, 0, 0, tzinfo=timezone.utc),
    )

    assert phase.clean() is None
    super_clean.assert_called_once_with()


def test_V2_389_C2_L268_false_missing_bound(monkeypatch):
    """Phủ nhánh L268->thoát hàm (Sai): thiếu start hoặc end."""
    super_clean = MagicMock()
    monkeypatch.setattr(PretalxModel, "clean", super_clean)
    phase = ReviewPhase(start=None, end=datetime(2026, 6, 2, 0, 0, 0, tzinfo=timezone.utc))

    assert phase.clean() is None
    super_clean.assert_called_once_with()
