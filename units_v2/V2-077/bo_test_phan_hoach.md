# V2-077 · `PretalxTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 133–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_077_PretalxTable___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``has_update_permission``, ``has_delete_permission``, ``self.default_columns``, ``self._order_by` (sau `super().__init__`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `has_update_permission` | P1: `None` → tự tính qua `has_event_permission(update_permission)`; P2: `bool` (`True`/`False`) → dùng trực tiếp | không có | không có biên số – chỉ phân hoạch |
| `has_delete_permission` | P1: `None` → tự tính qua `has_event_permission(delete_permission)`; P2: `bool` (`True`/`False`) → dùng trực tiếp | không có | không có biên số – chỉ phân hoạch |
| `self.default_columns` | P1: khác `None` (vd `["title"]`) | P2: `None` → `ImproperlyConfigured` | không có biên số – chỉ phân hoạch |
| `self._order_by` (sau `super().__init__`) | P1: rỗng/falsy (`None`, `()`) → gọi `_reflect_data_ordering()`; P2: truthy (vd `("title",)`) → không gọi `_reflect_data_ordering()` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-077-BB-01 | `has_update_permission`: P1; `has_delete_permission`: P1; `default_columns`: P1; `_order_by`: P1 | `DummyTable` có `default_columns=["title"]`, `has_event_permission` trả về `True` cho update và `False` cho delete, `_order_by=None` | `DummyTable(event=ev, user=u, for_export=True)` | Gọi `has_event_permission` cho cả update/delete, gán `has_update_permission=True`, `has_delete_permission=False`, `for_export=True`, gọi `_reflect_data_ordering()` | Đúng như kết quả mong đợi | Pass |
| V2-077-BB-02 | `has_update_permission`: P2; `has_delete_permission`: P2; `default_columns`: P1; `_order_by`: P2 | `DummyTable` có `default_columns=["title"]`, `_order_by=("title",)` | `DummyTable(has_update_permission=False, has_delete_permission=True, order_by=("title",))` | Không gọi `has_event_permission`, gán `has_update_permission=False`, `has_delete_permission=True`, không gọi `_reflect_data_ordering()` | Đúng như kết quả mong đợi | Pass |
| V2-077-BB-03 | `default_columns`: P2 | `NoColsTable` có `default_columns=None` | `NoColsTable(has_update_permission=True, has_delete_permission=True)` | Ném `ImproperlyConfigured("NoColsTable must declare default_columns.")` | Đúng như kết quả mong đợi | Pass |
| V2-077-BB-04 | `has_update_permission`: P2; `has_delete_permission`: P1; `default_columns`: P1; `_order_by`: P1 | `DummyTable` có `default_columns=["title"]`, `_order_by=()` | `DummyTable(has_update_permission=True, has_delete_permission=None)` | Chỉ gọi `has_event_permission` cho `delete_permission`, gọi `_reflect_data_ordering()` | Đúng như kết quả mong đợi | Pass |
