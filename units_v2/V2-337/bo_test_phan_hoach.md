# V2-337 · `TableExportView.export_table_class` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 74–77)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_337_TableExportView_export_table_class.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.object``, ``self.request.GET.get("table")` (khi `self.object` là `None`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.object` | P1: tồn tại (truthy, có `table_class`); P2: `None` (falsy) | không có | không có biên số – chỉ phân hoạch |
| `self.request.GET.get("table")` (khi `self.object` là `None`) | P1: có tên bảng (`str`, vd `"submissions"`); P2: vắng mặt (`None`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-337-BB-01 | `self.object`: P1 | `view.object = SimpleNamespace(table_class=MyTable)` | `view.export_table_class` | Trả về `MyTable`, không gọi `get_exportable_table` | Đúng như kết quả mong đợi | Pass |
| V2-337-BB-02 | `self.object`: P2; `GET["table"]`: P1 | `view.object = None`, `request.GET = {"table": "submissions"}`, stub `get_exportable_table` trả `SubTable` | `view.export_table_class` | Gọi `get_exportable_table(request.event, "submissions")` và trả về `SubTable` | Đúng như kết quả mong đợi | Pass |
| V2-337-BB-03 | `self.object`: P2; `GET["table"]`: P2 | `view.object = None`, `request.GET = {}`, stub `get_exportable_table` trả `None` | `view.export_table_class` | Gọi `get_exportable_table(request.event, None)` và trả về `None` | Đúng như kết quả mong đợi | Pass |
