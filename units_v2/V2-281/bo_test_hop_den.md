# Bộ kiểm thử Hộp đen hợp nhất — V2-281 (`get_htmx_current_url`)

- **File nguồn:** `src/pretalx/common/views/helpers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_281_get_htmx_current_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.headers["HX-Current-URL"]`, `request.is_secure()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.headers["HX-Current-URL"]` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: URL cùng host & scheme, không có query → trả về path; P2: URL cùng host & scheme, có query → trả về path?query | P3: thiếu header hoặc chuỗi rỗng "" → None; P4: URL khác host → None; P5: URL dùng http:// khi request.is_secure()=True → None | không có biên số – chỉ phân hoạch |
| `request.is_secure()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (cho phép http/https); P2: True (chỉ cho phép https) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-281-BB-01` | Phân hoạch | HX-Current-URL: P1; is_secure: P1 | host='example.com', is_secure=False | HX-Current-URL='http://example.com/orga/events/' | Trả về '/orga/events/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-02` | Phân hoạch | HX-Current-URL: P2; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='https://example.com/orga/events/?page=2&q=test' | Trả về '/orga/events/?page=2&q=test' | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-03` | Phân hoạch | HX-Current-URL: P3 | host='example.com', is_secure=False | headers={} (thiếu HX-Current-URL) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-04` | Phân hoạch | HX-Current-URL: P4 | host='example.com', is_secure=False | HX-Current-URL='http://evil.com/phish' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-281-BB-05` | Phân hoạch | HX-Current-URL: P5; is_secure: P2 | host='example.com', is_secure=True | HX-Current-URL='http://example.com/orga/' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
