"""V2-395 (Submission.score_categories) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.track` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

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


def test_V2_395_BB_01_without_track():
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(None)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    score_categories.filter.assert_called_once_with(
        models.Q(limit_tracks__isnull=True), active=True
    )
    filtered_qs.order_by.assert_called_once_with("id")


def test_V2_395_BB_02_with_track():
    track = object()
    sub, score_categories, filtered_qs, ordered_qs = _make_submission(track)

    result = Submission.score_categories.func(sub)

    assert result is ordered_qs
    expected_q = models.Q(limit_tracks__isnull=True) | models.Q(limit_tracks__in=[track])
    score_categories.filter.assert_called_once_with(expected_q, active=True)
    filtered_qs.order_by.assert_called_once_with("id")
