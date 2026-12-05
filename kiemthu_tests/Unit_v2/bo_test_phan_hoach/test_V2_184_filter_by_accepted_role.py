"""V2-184 (filter_by_accepted_role) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `role`, `qs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from unittest.mock import MagicMock

from pretalx.person.domain.queries.profile import filter_by_accepted_role


def test_V2_184_BB_01_speaker_role_filters_gt_zero():
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "speaker")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count__gt=0)


def test_V2_184_BB_02_submitter_role_filters_zero():
    qs = MagicMock()
    filtered = object()
    qs.filter.return_value = filtered

    result = filter_by_accepted_role(qs, "submitter")

    assert result is filtered
    qs.filter.assert_called_once_with(accepted_submission_count=0)


def test_V2_184_BB_03_empty_role_returns_unmodified_qs():
    qs = MagicMock()

    result = filter_by_accepted_role(qs, "")

    assert result is qs
    qs.filter.assert_not_called()


def test_V2_184_BB_04_none_role_returns_unmodified_qs():
    qs = MagicMock()

    result = filter_by_accepted_role(qs, None)

    assert result is qs
    qs.filter.assert_not_called()
