# Kiểm thử Hộp đen hợp nhất — V2-281 (`get_htmx_current_url`)

- **File nguồn:** `src/pretalx/common/views/helpers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_281_get_htmx_current_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.headers["HX-Current-URL"] | P1: URL cùng host & scheme, không có query → trả về path; P2: URL cùng host & scheme, có query → trả về path?query | P3: thiếu header hoặc chuỗi rỗng "" → None; P4: URL khác host → None; P5: URL dùng http:// khi request.is_secure()=True → None |
| Request.is_secure() | P1: False (cho phép http/https); P2: True (chỉ cho phép https) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-281-BB-01` | Phân hoạch | HX-Current-URL: P1; is_secure: P1 | host='example.com', is_secure=False | HX-Current-URL='http://example.com/orga/events/' | Trả về '/orga/events/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-02` | Phân hoạch | HX-Current-URL: P2; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='https://example.com/orga/events/?page=2&q=test' | Trả về '/orga/events/?page=2&q=test' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-03` | Phân hoạch | HX-Current-URL: P3 | host='example.com', is_secure=False | headers={} (thiếu HX-Current-URL) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-04` | Phân hoạch | HX-Current-URL: P4 | host='example.com', is_secure=False | HX-Current-URL='http://evil.com/phish' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-05` | Phân hoạch | HX-Current-URL: P5; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='http://example.com/orga/' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
