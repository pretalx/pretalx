# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-319` (`ReviewTable.submissions_reviewed`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_319_ReviewTable_submissions_reviewed.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã người dùng (self.request_user.pk) | Số nguyên (bước nhảy 1) | 42 | 0 (biên chưa lưu, không thể < 0); 1 (cận biên nhỏ nhất hợp lệ) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng hiện tại (self.request_user), Sự kiện hiện tại (self.event).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Người dùng hiện tại (self.request_user) | P1: có đối tượng người dùng; P2: không có người dùng (None) | Không có |
| Mã người dùng (self.request_user.pk) | P1: số nguyên dương (>= 1) | P2: chưa lưu hoặc bằng 0 (None hoặc 0) |
| Sự kiện hiện tại (self.event) | P1: có sự kiện hợp lệ | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-319-BB-01` | Phân hoạch | self.request_user: P1; self.event: P1 | self.request_user = None; self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-02` | Phân hoạch | self.request_user: P2; self.event: P1 | self.request_user = User(pk=None); self.event = event | table.submissions_reviewed | Trả về kết quả của Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-03` | Phân hoạch | self.request_user: P3; self.event: P1 | self.request_user = User(pk=42); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-04` | Biên | self.request_user.pk = 0 (biên falsy) | self.request_user = User(pk=0); self.event = event | table.submissions_reviewed | Trả về Review.objects.none(), không gọi Review.objects.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-319-BB-05` | Cận biên | self.request_user.pk = 1 (biên+1, truthy nhỏ nhất) | self.request_user = User(pk=1); self.event = event | table.submissions_reviewed | Gọi Review.objects.filter(user=request_user, submission__event=event).values_list('submission_id', flat=True) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_319_ReviewTable_submissions_reviewed.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_319_ReviewTable_submissions_reviewed.py
"""V2-319 (ReviewTable.submissions_reviewed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.request_user.pk
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request_user, self.event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.tables import submission as submission_module
from pretalx.orga.tables.submission import ReviewTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_review_stub(monkeypatch):
    none_result = ["EMPTY_QS"]
    values_result = [101, 102]
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = values_result
    objects_mock = MagicMock()
    objects_mock.none.return_value = none_result
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))
    return objects_mock, filtered_qs, none_result, values_result

def test_v2_319_bb_01_request_user_none(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = None
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_02_request_user_pk_none(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=None)
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_03_request_user_valid_pk(monkeypatch):
    objects_mock, filtered_qs, _, values_result = _make_review_stub(monkeypatch)
    user = SimpleNamespace(pk=42)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == values_result
    objects_mock.none.assert_not_called()
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_review_stub_bva(monkeypatch):
    none_result = ["EMPTY_QS"]
    values_result = [10]
    filtered_qs = MagicMock()
    filtered_qs.values_list.return_value = values_result
    objects_mock = MagicMock()
    objects_mock.none.return_value = none_result
    objects_mock.filter.return_value = filtered_qs
    monkeypatch.setattr(submission_module, "Review", SimpleNamespace(objects=objects_mock))
    return objects_mock, filtered_qs, none_result, values_result

def test_v2_319_bb_04_boundary_pk_zero(monkeypatch):
    objects_mock, _, none_result, _ = _make_review_stub_bva(monkeypatch)
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = SimpleNamespace(pk=0)
    table.event = SimpleNamespace(slug="ev")

    assert table.submissions_reviewed == none_result
    objects_mock.none.assert_called_once_with()
    objects_mock.filter.assert_not_called()

def test_v2_319_bb_05_boundary_pk_one(monkeypatch):
    objects_mock, filtered_qs, _, values_result = _make_review_stub_bva(monkeypatch)
    user = SimpleNamespace(pk=1)
    event = SimpleNamespace(slug="ev")
    table = ReviewTable.__new__(ReviewTable)
    table.request_user = user
    table.event = event

    assert table.submissions_reviewed == values_result
    objects_mock.filter.assert_called_once_with(user=user, submission__event=event)
    filtered_qs.values_list.assert_called_once_with("submission_id", flat=True)
```
