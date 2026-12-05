# Kiểm thử Hộp đen hợp nhất — V2-333 (`EventReviewSettings.get`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_333_EventReviewSettings_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request (trạng thái is_htmx(request)) | P1: True (HTMX request); P2: False (request thường) | không có |
| Request (giá trị get_htmx_target(request)) | P1: bắt đầu bằng "table-content" (vd "table-content", "table-content-main"); P2: không bắt đầu bằng "table-content" (vd "sidebar", "") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-333-BB-01` | Phân hoạch | is_htmx: P1; target: P1 (khớp chính xác) | is_htmx trả True, get_htmx_target trả "table-content", request.get_full_path() trả "/orga/event/e/settings/review/?page=2" | view.get(request) | Gọi render(request, "common/includes/table.html#table-content", {"table": view.table}), gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/?page=2", trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-02` | Phân hoạch | is_htmx: P1; target: P1 (tiền tố "table-content-") | is_htmx trả True, get_htmx_target trả "table-content-scores", request.get_full_path() trả "/orga/event/e/settings/review/" | view.get(request) | Render partial bảng và gắn response["HX-Push-Url"] = "/orga/event/e/settings/review/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-03` | Phân hoạch | is_htmx: P1; target: P2 | is_htmx trả True, get_htmx_target trả "sidebar" | view.get(request) | Không gọi render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-333-BB-04` | Phân hoạch | is_htmx: P2 | is_htmx trả False | view.get(request) | Không gọi get_htmx_target và render, gọi và trả về super().get(request) | Đúng như kết quả mong đợi | **Pass** |
