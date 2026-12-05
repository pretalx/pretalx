from types import SimpleNamespace
from unittest.mock import MagicMock

from django.db import models

from pretalx.submission.models.submission import Submission


def _make_submission(track):
    ordered_qs = object()
    filtered_qs = SimpleNamespace(order_by=MagicMock(return_value=ordered_qs))
    score_categories = SimpleNamespace(filter=MagicMock(return_value=filtered_qs))
    sub = SimpleNamespace(
        track=track,
        event=SimpleNamespace(score_categories=score_categories),
    )
    return sub, score_categories, filtered_qs, ordered_qs


def test_V2_395_C2_L629_true_track_present():
    """Phủ nhánh L629->L630 (Đúng): self.track có giá trị."""
    track = object()
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(track)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    expected_q = models.Q(limit_tracks__isnull=True) | models.Q(limit_tracks__in=[track])
    score_categories.filter.assert_called_once_with(expected_q, active=True)
    filtered_qs.order_by.assert_called_once_with("id")


def test_V2_395_C2_L629_false_track_none():
    """Phủ nhánh L629->L631 (Sai): self.track là None."""
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(None)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    score_categories.filter.assert_called_once_with(
        models.Q(limit_tracks__isnull=True), active=True
    )
    filtered_qs.order_by.assert_called_once_with("id")
