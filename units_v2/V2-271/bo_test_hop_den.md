# Kiểm thử Hộp đen hợp nhất — V2-271 (`handle_csrf_failure`)

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_271_handle_csrf_failure.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request | P1: request API (path_info bắt đầu bằng "/api/") → trả về JSON 403; P2: request web thường (path_info không bắt đầu bằng "/api/") → render trang lỗi CSRF trong ngữ cảnh event | không có (mọi đối tượng có path_info đều đi vào P1 hoặc P2) |
| Reason | P1: mặc định "" (chuỗi rỗng); P2: chuỗi lý do không rỗng (ví dụ "CSRF cookie not set.") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-271-BB-01` | Phân hoạch | request: P1; reason: P2 | Request GET /api/events/ | handle_csrf_failure(request, reason="Bad token") | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: Bad token"} và Access-Control-Allow-Origin: * | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-02` | Phân hoạch | request: P1; reason: P1 | Request POST /api/submissions/ | handle_csrf_failure(request) | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: "} | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-03` | Phân hoạch | request: P2; reason: P2 | Request POST /orga/event/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request, reason="Missing token") | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "Missing token") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-04` | Phân hoạch | request: P2; reason: P1 | Request POST /cfp/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request) | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |
