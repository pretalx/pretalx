# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-244` (`HtmlDateInput.format_value`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_244_HtmlDateInput_format_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Giá trị ngày đầu vào (value) | Ngày (bước nhảy 1 ngày) | 2025-05-09 | Mốc ngày nhuận: 2024-02-28 (-1 ngày), 2024-02-29, 2024-03-01 (+1 ngày); mốc cuối năm: 2024-12-30 (-1 ngày), 2024-12-31, 2025-01-01 (+1 ngày) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị ngày đầu vào (value) | P1: đối tượng ngày (dt.date) → định dạng "YYYY-MM-DD"; P2: đối tượng ngày giờ (dt.datetime) → định dạng "YYYY-MM-DD"; P3: chuỗi → trả về nguyên chuỗi; P4: None hoặc chuỗi rỗng "" → trả về nguyên value; P5: kiểu khác (vd: số nguyên) → trả về nguyên value | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-244-BB-01` | Phân hoạch | value: P1 (dt.date) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 5, 9)) | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-02` | Phân hoạch | value: P2 (dt.datetime) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 5, 9, 14, 30, 0)) | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-03` | Phân hoạch | value: P3 (str) | Khởi tạo đối tượng self giả | format_value("2025-05-09") | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-04` | Phân hoạch | value: P4 (None) | Khởi tạo đối tượng self giả | format_value(None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-05` | Phân hoạch | value: P4 ("") | Khởi tạo đối tượng self giả | format_value("") | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-06` | Phân hoạch | value: P5 (int) | Khởi tạo đối tượng self giả | format_value(12345) | 12345 | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-07` | Cận biên | value: 2024-02-28 (trước ngày nhuận -1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 2, 28)) | "2024-02-28" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-08` | Biên | value: 2024-02-29 (ngày nhuận cuối tháng 2) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 2, 29)) | "2024-02-29" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-09` | Cận biên | value: 2024-03-01 (sau ngày nhuận +1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 3, 1)) | "2024-03-01" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-10` | Cận biên | value: 2024-12-30 (trước ngày cuối năm -1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 12, 30)) | "2024-12-30" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-11` | Biên | value: 2024-12-31 (ngày cuối năm) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 12, 31)) | "2024-12-31" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-12` | Cận biên | value: 2025-01-01 (ngày đầu năm +1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 1, 1)) | "2025-01-01" | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_244_HtmlDateInput_format_value.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_244_HtmlDateInput_format_value.py
"""V2-244 (HtmlDateInput.format_value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): value
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_v2_244_bb_01_date_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), dt.date(2025, 5, 9)) == "2025-05-09"

def test_v2_244_bb_02_datetime_value():
    assert (
        HtmlDateInput.format_value(SimpleNamespace(), dt.datetime(2025, 5, 9, 14, 30, 0))
        == "2025-05-09"
    )

def test_v2_244_bb_03_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "2025-05-09") == "2025-05-09"

def test_v2_244_bb_04_none_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), None) is None

def test_v2_244_bb_05_empty_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "") == ""

def test_v2_244_bb_06_int_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), 12345) == 12345

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (dt.date(2024, 2, 28), "2024-02-28"),
        (dt.date(2024, 2, 29), "2024-02-29"),
        (dt.date(2024, 3, 1), "2024-03-01"),
        (dt.date(2024, 12, 30), "2024-12-30"),
        (dt.date(2024, 12, 31), "2024-12-31"),
        (dt.date(2025, 1, 1), "2025-01-01"),
    ],
)
def test_v2_244_bva_date_boundaries(value, expected):
    assert HtmlDateInput.format_value(SimpleNamespace(), value) == expected
```
