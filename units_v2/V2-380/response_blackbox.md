# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-380` (`signed_up_submission_codes`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_380_signed_up_submission_codes.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: True (người dùng ẩn danh); P2: False (người dùng đã đăng nhập) | — |
| Event | P1: đối tượng sự kiện hợp lệ | — |
| Danh sách mã từ signed_up_submissions_for_user(event | user) | P1: rỗng []; P2: có >= 1 mã đề xuất |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-380-BB-01` | Phân hoạch | user.is_anonymous: P1; event: P1 | signed_up_submissions_for_user được stub | signed_up_submission_codes(event, user(is_anonymous=True)) | set(), không gọi signed_up_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-02` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P1 | signed_up_submissions_for_user trả về danh sách rỗng [] | signed_up_submission_codes(event, user(is_anonymous=False)) | set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-03` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P2 | signed_up_submissions_for_user trả về ["ABC123", "XYZ789"] | signed_up_submission_codes(event, user(is_anonymous=False)) | {"ABC123", "XYZ789"} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_380_signed_up_submission_codes.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_380_signed_up_submission_codes.py
"""V2-380 (signed_up_submission_codes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.is_anonymous, event, danh sách mã từ signed_up_submissions_for_user(event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries

from pretalx.submission.domain.queries.submission import signed_up_submission_codes

def _make_qs_stub(codes):
    distinct_mock = MagicMock(return_value=codes)
    values_list_mock = MagicMock(return_value=SimpleNamespace(distinct=distinct_mock))
    return SimpleNamespace(values_list=values_list_mock), values_list_mock, distinct_mock

def test_V2_380_BB_01_anonymous_user_returns_empty_set(monkeypatch):
    stub_fn = MagicMock()
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=True)

    assert signed_up_submission_codes(event, user) == set()
    stub_fn.assert_not_called()

def test_V2_380_BB_02_authenticated_user_no_signups(monkeypatch):
    qs_stub, values_list_mock, distinct_mock = _make_qs_stub([])
    stub_fn = MagicMock(return_value=qs_stub)
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=False)

    assert signed_up_submission_codes(event, user) == set()
    stub_fn.assert_called_once_with(event, user)
    values_list_mock.assert_called_once_with("code", flat=True)
    distinct_mock.assert_called_once_with()

def test_V2_380_BB_03_authenticated_user_with_signups(monkeypatch):
    qs_stub, values_list_mock, distinct_mock = _make_qs_stub(["ABC123", "XYZ789"])
    stub_fn = MagicMock(return_value=qs_stub)
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=False)

    assert signed_up_submission_codes(event, user) == {"ABC123", "XYZ789"}
    stub_fn.assert_called_once_with(event, user)
    values_list_mock.assert_called_once_with("code", flat=True)
    distinct_mock.assert_called_once_with()
```
