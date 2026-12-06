# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-350` (`SubmissionViewMixin.submission_comment_count`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_350_SubmissionViewMixin_submission_comment_count.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã bài nộp (self.submission.pk) | Số nguyên (bước nhảy 1) | 42 | 0 (chưa lưu, không thể < 0); 1 (nhỏ nhất hợp lệ) |
| Số bình luận của bài nộp (self.submission.comments.count()) | Số lượng phần tử (bước nhảy 1) | 5 bình luận | 0 bình luận (không thể < 0); 1 bình luận |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng bài nộp (self.submission), Cờ bật bình luận bài nộp (use_submission_comments).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đối tượng bài nộp (self.submission) | P1: có đối tượng bài nộp; P2: không có bài nộp (None) | Không có |
| Mã bài nộp (self.submission.pk) | P1: số nguyên dương (>= 1) | P2: chưa lưu hoặc bằng 0 (None hoặc 0) |
| Cờ bật bình luận bài nộp (use_submission_comments) | P1: bật (True); P2: tắt (False) | Không có |
| Số bình luận của bài nộp (comments.count()) | P1: từ 0 bình luận trở lên (>= 0) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-350-BB-01` | Phân hoạch | submission: P1; pk: P1; flag: P1 (True); count: P1 (5) | submission.pk = 42, comments.count() = 5, use_submission_comments = True | view.submission_comment_count | 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-02` | Phân hoạch | submission: P2 (None) | self.submission = None, use_submission_comments = True | view.submission_comment_count | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-03` | Phân hoạch | submission: P1; pk: P2 (None) | submission.pk = None, use_submission_comments = True | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-04` | Phân hoạch | submission: P1; pk: P1; flag: P2 (False) | submission.pk = 42, use_submission_comments = False | view.submission_comment_count | None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-05` | Biên | self.submission.pk = 0 | use_submission_comments = True, comments.count() = 3 | submission.pk = 0 | Trả về None (không gọi comments.count()) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-06` | Cận biên | self.submission.pk = 1 | use_submission_comments = True, comments.count() = 3 | submission.pk = 1 | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-07` | Biên | comments.count() = 0 | submission.pk = 1, use_submission_comments = True | comments.count() = 0 | Trả về 0 (không phải None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-350-BB-08` | Cận biên | comments.count() = 1 | submission.pk = 1, use_submission_comments = True | comments.count() = 1 | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_350_SubmissionViewMixin_submission_comment_count.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_350_SubmissionViewMixin_submission_comment_count.py
"""V2-350 (SubmissionViewMixin.submission_comment_count) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.submission.pk, self.submission.comments.count()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.submission, get_feature_flag("use_submission_comments")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.views.submission import SubmissionViewMixin

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_view(submission, comments_flag):
    view = SubmissionViewMixin()
    view.submission = submission
    event = SimpleNamespace(
        get_feature_flag=MagicMock(
            side_effect=lambda name: comments_flag if name == "use_submission_comments" else False
        )
    )
    view.request = SimpleNamespace(event=event)
    return view

def test_V2_350_BB_01_valid_submission_and_flag_enabled_returns_count():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=42, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, True)

    assert view.submission_comment_count == 5
    count_mock.assert_called_once_with()

def test_V2_350_BB_02_none_submission_returns_none():
    view = _make_view(None, True)

    assert view.submission_comment_count is None

def test_V2_350_BB_03_unsaved_submission_none_pk_returns_none():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=None, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, True)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

def test_V2_350_BB_04_feature_flag_disabled_returns_none():
    count_mock = MagicMock(return_value=5)
    submission = SimpleNamespace(pk=42, comments=SimpleNamespace(count=count_mock))
    view = _make_view(submission, False)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_view_bva(pk, count_value):
    count_mock = MagicMock(return_value=count_value)
    view = SubmissionViewMixin()
    view.submission = SimpleNamespace(pk=pk, comments=SimpleNamespace(count=count_mock))
    view.request = SimpleNamespace(
        event=SimpleNamespace(get_feature_flag=lambda name: name == "use_submission_comments")
    )
    return view, count_mock

def test_V2_350_BB_05_boundary_pk_zero_returns_none():
    view, count_mock = _make_view_bva(pk=0, count_value=3)

    assert view.submission_comment_count is None
    count_mock.assert_not_called()

def test_V2_350_BB_06_adjacent_boundary_pk_one_returns_count():
    view, count_mock = _make_view_bva(pk=1, count_value=3)

    assert view.submission_comment_count == 3
    count_mock.assert_called_once_with()

def test_V2_350_BB_07_boundary_comment_count_zero():
    view, count_mock = _make_view_bva(pk=1, count_value=0)

    result = view.submission_comment_count
    assert result == 0
    assert result is not None
    count_mock.assert_called_once_with()

def test_V2_350_BB_08_adjacent_boundary_comment_count_one():
    view, count_mock = _make_view_bva(pk=1, count_value=1)

    assert view.submission_comment_count == 1
    count_mock.assert_called_once_with()
```
