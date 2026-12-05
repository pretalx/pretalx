# V2-261 · `BooleanFilter.selected_values` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 395–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_261_BooleanFilter_selected_values.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `None` → `[EMPTY_VALUE]`; P2: `True` (hoặc truthy khác `None`) → `["true"]`; P3: `False` (hoặc falsy khác `None`) → `["false"]` | không có | `bool`/`None` – không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-261-BB-01 | `value`: P1 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, None)` | `[EMPTY_VALUE]` (`["__none__"]`) | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-02 | `value`: P2 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, True)` | `["true"]` | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-03 | `value`: P3 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, False)` | `["false"]` | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-04 | `value`: P3 (falsy khác `None`) | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, 0)` | `["false"]` | Đúng như kết quả mong đợi | Pass |
