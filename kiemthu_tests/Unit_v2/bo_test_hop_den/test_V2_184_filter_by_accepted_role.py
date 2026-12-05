"""V2-184 (filter_by_accepted_role) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
