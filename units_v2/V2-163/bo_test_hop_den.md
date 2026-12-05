# Bộ kiểm thử Hộp đen hợp nhất — V2-163 (`error_view`)

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_163_error_view.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `status_code` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 399, 400, 401; 402, 403, 404, 405; 499, 500, 501; 4030, 4031, 4032.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `status_code` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 4031 -> handle_csrf_failure; P2: 500 -> handle_500; P3: 400/403/404 -> error_view_function | P4: mã khác (401, 405, 4030, 4032...) -> KeyError | 399, 400, 401; 402, 403, 404, 405; 499, 500, 501; 4030, 4031, 4032 |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U276-BB-01` | Phân hoạch | status_code: P1 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-02` | Phân hoạch | status_code: P2 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-03` | Phân hoạch | status_code: P3 | - | error_view(404)(request) | Hàm trả về gọi handle_404(request, exception=Http404()); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-04` | Phân hoạch | status_code: P4 | - | error_view(418) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-05` | Biên | status_code: 4031 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-06` | Biên | status_code: 500 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-07` | Biên | status_code: 400 | - | error_view(400)(request) | Hàm trả về gọi handle_400 với exception SuspiciousOperation; response status 400 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-08` | Biên | status_code: 403 | - | error_view(403)(request) | Gọi handle_403(request, exception=PermissionDenied()); response status 403 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-09` | Biên | status_code: 404 | - | error_view(404)(request, 'x', a=1) | Gọi handle_404 với Http404 (args/kwargs bị bỏ qua); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-10` | Cận biên | status_code: 4030, 4032 | - | error_view(4030), error_view(4032) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-11` | Cận biên | status_code: 499, 501 | - | error_view(499), error_view(501) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `U276-BB-12` | Cận biên | status_code: 399, 401, 402, 405 | - | error_view(399), error_view(401), error_view(402), error_view(405) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
