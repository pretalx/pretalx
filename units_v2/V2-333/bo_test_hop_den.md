# Bộ kiểm thử Hộp đen hợp nhất — V2-333 (`EventReviewSettings.get`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_333_EventReviewSettings_get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request (trạng thái is_htmx(request))`, `request (giá trị get_htmx_target(request))`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request (trạng thái is_htmx(request))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (HTMX request); P2: False (request thường) | không có | không có biên số – chỉ phân hoạch |
| `request (giá trị get_htmx_target(request))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: bắt đầu bằng "table-content" (vd "table-content", "table-content-main"); P2: không bắt đầu bằng "table-content" (vd "sidebar", "") | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-333-BB-01` | Phân hoạch | is_htmx: P1; target: P1 (khớp chính xác) | is_htmx trả True, get_htmx_target trả "table-content", request.get_full_path() trả "/orga/event/e/settings/review/?page=2" | view.get(request) | Gọi render(request, "common/includes/table.html#table-content", {"table": view.table}), gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/?page=2", trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-02` | Phân hoạch | is_htmx: P1; target: P1 (tiền tố "table-content-") | is_htmx trả True, get_htmx_target trả "table-content-scores", request.get_full_path() trả "/orga/event/e/settings/review/" | view.get(request) | Render partial bảng và gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-03` | Phân hoạch | is_htmx: P1; target: P2 | is_htmx trả True, get_htmx_target trả "sidebar" | view.get(request) | Không gọi render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-04` | Phân hoạch | is_htmx: P2 | is_htmx trả False | view.get(request) | Không gọi get_htmx_target và render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |
