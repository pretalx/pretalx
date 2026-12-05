"""V2-395 (Submission.score_categories) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.track
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
