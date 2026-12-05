# V2-262 · `TableFilterSet.is_set` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 540–545)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_262_TableFilterSet_is_set.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``name` / `self.filters``, `trạng thái `table_filter` & `self.values[name]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `name` / `self.filters` | P1: `name` không có trong `self.filters` → `False`; P2: `name` có trong `self.filters` → đánh giá `has_value(value) and not is_default(value)` | không có | không có biên số – chỉ phân hoạch |
| trạng thái `table_filter` & `self.values[name]` | P1: `has_value=True, is_default=False` → `True`; P2: `has_value=True, is_default=True` → `False`; P3: `has_value=False` → `False` | P4: thiếu khóa `name` trong `self.values` → `KeyError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-262-BB-01 | `name`/`filters`: P1 | `self.filters = {}`, `self.values = {}` | `is_set("unknown")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-262-BB-02 | `name`/`filters`: P2; trạng thái: P1 | `filters={"state": f}` (`has_value=True, is_default=False`), `values={"state": "acc"}` | `is_set("state")` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-262-BB-03 | `name`/`filters`: P2; trạng thái: P2 | `filters={"state": f}` (`has_value=True, is_default=True`), `values={"state": "all"}` | `is_set("state")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-262-BB-04 | `name`/`filters`: P2; trạng thái: P3 | `filters={"state": f}` (`has_value=False, is_default=False`), `values={"state": None}` | `is_set("state")` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-262-BB-05 | `name`/`filters`: P2; trạng thái: P4 | `filters={"state": f}`, `values={}` | `is_set("state")` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
