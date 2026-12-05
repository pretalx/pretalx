# V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Hộp trắng (C2)
from datetime import datetime, timezone
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionStats


pytestmark = pytest.mark.unit


def test_V2_357_c2_multiple_dates_true_branch(monkeypatch):
    """Phủ nhánh L1100->L1101 (Đúng): len(dates) > 1."""
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: "sub_ct",
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: [
            SimpleNamespace(timestamp=datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc)),
            SimpleNamespace(timestamp=datetime(2026, 6, 3, 10, 0, tzinfo=timezone.utc)),
        ],
    )
    view = SimpleNamespace(
        submissions=[SimpleNamespace(id=10), SimpleNamespace(id=11)],
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )

    result = SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats)
    assert result == [
        {"x": "2026-06-01", "y": 1},
        {"x": "2026-06-02", "y": 0},
        {"x": "2026-06-03", "y": 1},
    ]


def test_V2_357_c2_single_or_zero_dates_false_branch(monkeypatch):
    """Phủ nhánh L1100->thoát hàm (Sai): len(dates) <= 1."""
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: "sub_ct",
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: [
            SimpleNamespace(timestamp=datetime(2026, 6, 1, 10, 0, tzinfo=timezone.utc)),
        ],
    )
    view = SimpleNamespace(
        submissions=[SimpleNamespace(id=10)],
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )

    assert SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats) is None
