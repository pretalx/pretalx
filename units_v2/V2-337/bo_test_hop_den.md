# Bộ kiểm thử Hộp đen hợp nhất — V2-337 (`TableExportView.export_table_class`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_337_TableExportView_export_table_class.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.object`, `self.request.GET.get("table") (khi self.object là None)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.object` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tồn tại (truthy, có table_class); P2: None (falsy) | không có | không có biên số – chỉ phân hoạch |
| `self.request.GET.get("table") (khi self.object là None)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có tên bảng (str, vd "submissions"); P2: vắng mặt (None) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-337-BB-01` | Phân hoạch | self.object: P1 | view.object = SimpleNamespace(table_class=MyTable) | view.export_table_class | Trả về MyTable, không gọi get_exportable_table | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-02` | Phân hoạch | self.object: P2; GET["table"]: P1 | view.object = None, request.GET = {"table": "submissions"}, stub get_exportable_table trả SubTable | view.export_table_class | Gọi get_exportable_table(request.event, "submissions") và trả về SubTable | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-03` | Phân hoạch | self.object: P2; GET["table"]: P2 | view.object = None, request.GET = {}, stub get_exportable_table trả None | view.export_table_class | Gọi get_exportable_table(request.event, None) và trả về None | Đúng như kết quả mong đợi | **Pass** |
