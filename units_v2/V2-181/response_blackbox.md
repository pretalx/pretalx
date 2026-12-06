# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-181` (`ReviewViewMixin.read_only`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_181_ReviewViewMixin_read_only.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-181-BB-01` | Phân hoạch yếu | is_speaker: P1 (True) | User là diễn giả của submission | exists()=True | Trả về True, không gọi has_perm | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-02` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P1 (True) | Review đã lưu (adding=False), user có quyền update_review | exists()=False, object._state.adding=False, has_perm=True | Trả về False, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-03` | Phân hoạch yếu | is_speaker: P2; object: P1 (đã lưu); has_perm: P2 (False) | Review đã lưu (adding=False), user không có quyền update_review | exists()=False, object._state.adding=False, has_perm=False | Trả về True, gọi has_perm("submission.update_review", review) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-04` | Phân hoạch yếu | is_speaker: P2; object: P2 (None); has_perm: P1 (True) | Chưa có review (object=None, get_object()=None), user có quyền review_submission | exists()=False, object=None, has_perm=True | Trả về False, gọi has_perm("submission.review_submission", submission) | Đúng như kết quả mong đợi | **Pass** |
| `V2-181-BB-05` | Phân hoạch yếu | is_speaker: P2; object: P2 (adding=True); has_perm: P2 (False) | Review mới chưa lưu (adding=True), user không có quyền review_submission | exists()=False, object._state.adding=True, has_perm=False | Trả về True, gọi has_perm("submission.review_submission", review) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_181_ReviewViewMixin_read_only.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_181_ReviewViewMixin_read_only.py
"""V2-181 (ReviewViewMixin.read_only) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.orga.views.review import ReviewViewMixin

class DummyReviewView(ReviewViewMixin):
    pass

def _make_view(*, is_speaker, obj, get_obj_val, has_perm_val):
    view = DummyReviewView()
    speakers_qs = MagicMock()
    speakers_qs.exists.return_value = is_speaker
    speakers_mgr = MagicMock()
    speakers_mgr.filter.return_value = speakers_qs
    submission = SimpleNamespace(speakers=speakers_mgr)
    user = SimpleNamespace(has_perm=MagicMock(return_value=has_perm_val))

    view.submission = submission
    view.request = SimpleNamespace(user=user)
    view.object = obj
    view.get_object = MagicMock(return_value=get_obj_val)
    return view, user, submission

def test_V2_181_BB_01_speaker_is_always_read_only():
    view, user, _ = _make_view(is_speaker=True, obj=None, get_obj_val=None, has_perm_val=True)

    assert view.read_only is True
    user.has_perm.assert_not_called()

def test_V2_181_BB_02_existing_review_with_update_perm_is_writable():
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=True)

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.update_review", review)

def test_V2_181_BB_03_existing_review_without_update_perm_is_read_only():
    review = SimpleNamespace(_state=SimpleNamespace(adding=False))
    view, user, _ = _make_view(is_speaker=False, obj=review, get_obj_val=review, has_perm_val=False)

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.update_review", review)

def test_V2_181_BB_04_no_review_with_review_perm_uses_submission():
    view, user, submission = _make_view(
        is_speaker=False, obj=None, get_obj_val=None, has_perm_val=True
    )

    assert view.read_only is False
    user.has_perm.assert_called_once_with("submission.review_submission", submission)

def test_V2_181_BB_05_unsaved_review_without_review_perm_is_read_only():
    review = SimpleNamespace(_state=SimpleNamespace(adding=True))
    view, user, _ = _make_view(
        is_speaker=False, obj=review, get_obj_val=review, has_perm_val=False
    )

    assert view.read_only is True
    user.has_perm.assert_called_once_with("submission.review_submission", review)
```
