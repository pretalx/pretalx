# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-100` (`get_option_count_help_text`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/validators/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_100_get_option_count_help_text.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn tối thiểu (`min_number`) | Số nguyên (bước nhảy 1) | 2 | `0` (biên falsy, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |
| Số lựa chọn tối đa (`max_number`) | Số nguyên (bước nhảy 1) | 4 | `0` (biên falsy, không thể < 0), `1` (cận biên `0+1`); so với `min=2`: `2` (`=min`), `3` (`min+1`); so với `min=3`: `2` (`min-1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Văn bản trợ giúp gốc (`text`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lựa chọn tối thiểu (`min_number`) | P1: None hoặc 0 (không giới hạn dưới); P2: số nguyên >= 1 | — |
| Số lựa chọn tối đa (`max_number`) | P1: None hoặc 0 (không giới hạn trên); P2: số nguyên >= 1 | — |
| Văn bản trợ giúp gốc (`text`) | P1: rỗng hoặc None; P2: chuỗi có nội dung | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-100-BB-01` | Phân hoạch | min_number: P1; max_number: P1; text: P2 | - | text='Pick', min=None, max=None | 'Pick' (giữ nguyên) | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-02` | Phân hoạch | min_number: P2; max_number: P2; text: P2 | - | text='Pick', min=2, max=4 | 'Pick Please select between 2 and 4 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-03` | Phân hoạch | min_number: P2; max_number: P1; text: P1 | - | text=None, min=1, max=None | 'Please select at least 1 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-04` | Phân hoạch | min_number: P1; max_number: P2; text: P1 | - | text='', min=0, max=4 | 'Please select at most 4 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-05` | Biên | max_number: =min (P2) | - | text='', min=2, max=2 | 'Please select exactly 2 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-06` | Cận biên | max_number: min+1 (P2) | - | text='Pick', min=2, max=3 | 'Pick Please select between 2 and 3 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-07` | Cận biên | max_number: min-1 (P2) | - | text='', min=3, max=2 | 'Please select between 3 and 2 options.' [NGHI LỖI: không kiểm tra min>max] | Fail (NGHI LỖI: không kiểm tra min>max) | **Fail** |
| `V2-100-BB-08` | Cận biên | min_number: 1 (0+1 với max=4) | - | text='Pick', min=1, max=4 | 'Pick Please select between 1 and 4 options.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-09` | Biên | max_number: 0 (biên falsy; không thể < 0) | - | text='Pick', min=None, max=0 | 'Pick' (giữ nguyên) | Đúng như kết quả mong đợi | **Pass** |
| `V2-100-BB-10` | Cận biên | max_number: 1 (0+1 với min=None) | - | text='', min=None, max=1 | 'Please select at most 1 options.' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_100_get_option_count_help_text.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_100_get_option_count_help_text.py
"""V2-100 (get_option_count_help_text) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): min_number, max_number
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.submission.validators.question import get_option_count_help_text

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


@pytest.mark.parametrize(
    "text, min_number, max_number, expected",
    [
        ("Pick", None, None, "Pick"),
        ("Pick", 2, 4, "Pick Please select between 2 and 4 options."),
        (None, 1, None, "Please select at least 1 options."),
        ("", 0, 4, "Please select at most 4 options."),
    ],
    ids=["V2-100-BB-01", "V2-100-BB-02", "V2-100-BB-03", "V2-100-BB-04"],
)
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


@pytest.mark.parametrize(
    "text, min_number, max_number, expected",
    [
        ("", 2, 2, "Please select exactly 2 options."),
        ("Pick", 2, 3, "Pick Please select between 2 and 3 options."),
        ("Pick", 1, 4, "Pick Please select between 1 and 4 options."),
        ("Pick", None, 0, "Pick"),
        ("", None, 1, "Please select at most 1 options."),
    ],
    ids=["V2-100-BB-05", "V2-100-BB-06", "V2-100-BB-08", "V2-100-BB-09", "V2-100-BB-10"],
)
def test_get_option_count_help_text_bva(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected


# NGHI LỖI: không kiểm tra min>max
def test_V2_100_BB_07():
    assert get_option_count_help_text("", 3, 2) != "Please select between 3 and 2 options."
```
