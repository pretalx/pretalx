# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-184` (`filter_by_accepted_role`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/queries/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_184_filter_by_accepted_role.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-184-BB-01` | Phân hoạch yếu | role: P1 ("speaker") | qs là stub QuerySet | filter_by_accepted_role(qs, "speaker") | Trả về kết quả của qs.filter(accepted_submission_count__gt=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-02` | Phân hoạch yếu | role: P2 ("submitter") | qs là stub QuerySet | filter_by_accepted_role(qs, "submitter") | Trả về kết quả của qs.filter(accepted_submission_count=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-03` | Phân hoạch yếu | role: P3 ("") | qs là stub QuerySet | filter_by_accepted_role(qs, "") | Trả về chính qs, không gọi qs.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-184-BB-04` | Phân hoạch yếu | role: P3 (None) | qs là stub QuerySet | filter_by_accepted_role(qs, None) | Trả về chính qs, không gọi qs.filter | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_184_filter_by_accepted_role.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_184_filter_by_accepted_role.py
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
```
