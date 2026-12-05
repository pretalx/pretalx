# Kiểm thử Hộp đen hợp nhất — V2-337 (`TableExportView.export_table_class`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_337_TableExportView_export_table_class.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object | P1: tồn tại (truthy, có table_class); P2: None (falsy) | không có |
| Self.request.GET.get("table") (khi self.object là None) | P1: có tên bảng (str, vd "submissions"); P2: vắng mặt (None) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-337-BB-01` | Phân hoạch | self.object: P1 | view.object = SimpleNamespace(table_class=MyTable) | view.export_table_class | Trả về MyTable, không gọi get_exportable_table | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-02` | Phân hoạch | self.object: P2; GET["table"]: P1 | view.object = None, request.GET = {"table": "submissions"}, stub get_exportable_table trả SubTable | view.export_table_class | Gọi get_exportable_table(request.event, "submissions") và trả về SubTable | Đúng như kết quả mong đợi | **Pass** |
| `V2-337-BB-03` | Phân hoạch | self.object: P2; GET["table"]: P2 | view.object = None, request.GET = {}, stub get_exportable_table trả None | view.export_table_class | Gọi get_exportable_table(request.event, None) và trả về None | Đúng như kết quả mong đợi | **Pass** |
