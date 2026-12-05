# Bộ kiểm thử Hộp đen hợp nhất — V2-271 (`handle_csrf_failure`)

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_271_handle_csrf_failure.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request`, `reason`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: request API (path_info bắt đầu bằng "/api/") → trả về JSON 403; P2: request web thường (path_info không bắt đầu bằng "/api/") → render trang lỗi CSRF trong ngữ cảnh event | không có (mọi đối tượng có path_info đều đi vào P1 hoặc P2) | không có biên số – chỉ phân hoạch |
| `reason` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mặc định "" (chuỗi rỗng); P2: chuỗi lý do không rỗng (ví dụ "CSRF cookie not set.") | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-271-BB-01` | Phân hoạch | request: P1; reason: P2 | Request GET /api/events/ | handle_csrf_failure(request, reason="Bad token") | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: Bad token"} và Access-Control-Allow-Origin: * | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-02` | Phân hoạch | request: P1; reason: P1 | Request POST /api/submissions/ | handle_csrf_failure(request) | Trả về JsonResponse status 403 với body {"detail": "CSRF Failed: "} | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-03` | Phân hoạch | request: P2; reason: P2 | Request POST /orga/event/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request, reason="Missing token") | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "Missing token") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |
| `V2-271-BB-04` | Phân hoạch | request: P2; reason: P1 | Request POST /cfp/, stub _render_in_event_context và csrf.csrf_failure | handle_csrf_failure(request) | Gọi _render_in_event_context thực thi csrf.csrf_failure(request, "") và trả về response tương ứng | Đúng như kết quả mong đợi | **Pass** |
