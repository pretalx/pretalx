# V2-244 · `HtmlDateInput.format_value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 525–528)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_244_HtmlDateInput_format_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `dt.date` → định dạng `"YYYY-MM-DD"`; P2: `dt.datetime` → định dạng `"YYYY-MM-DD"`; P3: `str` → trả về nguyên chuỗi; P4: `None` hoặc `""` (falsy) → trả về nguyên `value`; P5: kiểu khác (vd: `int`) → trả về nguyên `value` | không có | ngày chuyển năm/năm nhuận (`YYYY-MM-DD`, bước `±1 ngày`): `2024-02-28`, `2024-02-29`, `2024-03-01`, `2024-12-31`, `2025-01-01` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-244-BB-01 | `value`: P1 (`dt.date`) | Khởi tạo đối tượng `self` giả | `format_value(dt.date(2025, 5, 9))` | `"2025-05-09"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-02 | `value`: P2 (`dt.datetime`) | Khởi tạo đối tượng `self` giả | `format_value(dt.datetime(2025, 5, 9, 14, 30, 0))` | `"2025-05-09"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-03 | `value`: P3 (`str`) | Khởi tạo đối tượng `self` giả | `format_value("2025-05-09")` | `"2025-05-09"` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-04 | `value`: P4 (`None`) | Khởi tạo đối tượng `self` giả | `format_value(None)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-05 | `value`: P4 (`""`) | Khởi tạo đối tượng `self` giả | `format_value("")` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-244-BB-06 | `value`: P5 (`int`) | Khởi tạo đối tượng `self` giả | `format_value(12345)` | `12345` | Đúng như kết quả mong đợi | Pass |
