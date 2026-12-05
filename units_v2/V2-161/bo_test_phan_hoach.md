# V2-161 · `PretalxTable.configuration_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 374–383)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_161_PretalxTable_configuration_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.available_columns``, ``self.configurable``, ``self.default_columns``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.available_columns``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.configurable` | P1: `False` → trả về `None`; P2: `True` → tiếp tục kiểm tra cột | Không có | không có biên (`bool`) |
| `self.default_columns` | P1: falsy (`[]` hoặc `None`); P2: truthy (VD: `["title"]`) | Không có | không có biên số – chỉ phân hoạch |
| `self.available_columns` | P1: rỗng (`len == 0`); P2: không rỗng (`len > 0`) | Không có | `len(available_columns)`: 0 (biên `> 0` sai), 1 (cận biên `0+1`, `> 0` đúng) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-161-BB-01 | `configurable`: P1 (`False`) | `configurable=False`, `default_columns=['title']`, `available_columns=['col1']` | `PretalxTable.configuration_form.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-02 | `configurable`: P2 (`True`); `default_columns`: P1 (`[]`); `available_columns`: P1 (`[]`) | Không có cột mặc định và không có cột khả dụng | `PretalxTable.configuration_form.func(self)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-03 | `configurable`: P2 (`True`); `default_columns`: P2 (`['title']`); `available_columns`: P1 (`[]`) | Có cột mặc định, `available_columns` rỗng | `PretalxTable.configuration_form.func(self)` | Trả về `TablePreferencesForm(table=self)` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-04 | `configurable`: P2 (`True`); `default_columns`: P1 (`[]`); `available_columns`: P2 (`['extra']`) | Không có cột mặc định, có cột khả dụng | `PretalxTable.configuration_form.func(self)` | Trả về `TablePreferencesForm(table=self)` | Đúng như kết quả mong đợi | Pass |
| V2-161-BB-05 | `configurable`: P2 (`True`); `default_columns`: P2; `available_columns`: P2 | Có cả cột mặc định và cột khả dụng | `PretalxTable.configuration_form.func(self)` | Trả về `TablePreferencesForm(table=self)` | Đúng như kết quả mong đợi | Pass |
