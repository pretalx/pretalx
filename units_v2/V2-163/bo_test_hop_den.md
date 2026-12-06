# Kiểm thử Hộp đen hợp nhất — V2-163 (`error_view`)

- **File nguồn:** `src/pretalx/common/views/errors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_163_error_view.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã trạng thái (status_code) | Số nguyên (bước nhảy 1) | 404 | quanh 400: 399, 400, 401; quanh 403 và 404: 402, 403, 404, 405; quanh 500: 499, 500, 501; quanh 4031: 4030, 4031, 4032 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã trạng thái (status_code) | P1: 4031 → trả về handle_csrf_failure; P2: 500 → trả về handle_500; P3: 400 hoặc 403 hoặc 404 → trả về hàm xử lý lỗi tương ứng | P4: mã khác (vd 399, 401, 402, 405, 418, 499, 501, 4030, 4032) → ném KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-163-BB-01` | Phân hoạch | status_code: P1 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-02` | Phân hoạch | status_code: P2 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-03` | Phân hoạch | status_code: P3 | - | error_view(404)(request) | Hàm trả về gọi handle_404(request, exception=Http404()); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-04` | Phân hoạch | status_code: P4 | - | error_view(418) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-05` | Biên | status_code: 4031 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-06` | Biên | status_code: 500 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-07` | Biên | status_code: 400 | - | error_view(400)(request) | Hàm trả về gọi handle_400 với exception SuspiciousOperation; response status 400 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-08` | Biên | status_code: 403 | - | error_view(403)(request) | Gọi handle_403(request, exception=PermissionDenied()); response status 403 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-09` | Biên | status_code: 404 | - | error_view(404)(request, 'x', a=1) | Gọi handle_404 với Http404 (args/kwargs bị bỏ qua); response status 404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-10` | Cận biên | status_code: 4030, 4032 | - | error_view(4030), error_view(4032) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-11` | Cận biên | status_code: 499, 501 | - | error_view(499), error_view(501) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-163-BB-12` | Cận biên | status_code: 399, 401, 402, 405 | - | error_view(399), error_view(401), error_view(402), error_view(405) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
