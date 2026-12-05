# Bộ kiểm thử Hộp đen hợp nhất — V2-162 (`conditional_cache_page`)

- **File nguồn:** `src/pretalx/common/views/cache.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_162_conditional_cache_page.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.method`, `condition`, `timeout, cache, key_prefix, server_timeout, headers`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'GET' → kiểm tra condition rồi cache; P2: khác 'GET' (POST, DELETE...) → gọi trực tiếp func | Không có | không có biên số – chỉ phân hoạch |
| `condition` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → dùng etag_cache_page; P2: hàm trả về True → dùng etag_cache_page; P3: hàm trả về False → gọi trực tiếp func | Không có | không có biên số – chỉ phân hoạch |
| `timeout, cache, key_prefix, server_timeout, headers` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mặc định hoặc giá trị cụ thể → truyền tiếp cho etag_cache_page | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-162-BB-01` | Phân hoạch | request.method: P2 ('POST'); condition: P2 | etag_cache_page được stub | Gọi view đã wrap với POST request | Gọi trực tiếp func, không gọi condition và etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-02` | Phân hoạch | request.method: P1 ('GET'); condition: P3 (False) | condition trả về False | Gọi view đã wrap với GET request | Bỏ qua cache, gọi trực tiếp func, không gọi etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-03` | Phân hoạch | request.method: P1 ('GET'); condition: P1 (None) | condition=None; stub etag_cache_page | Gọi view đã wrap với GET request | Gọi etag_cache_page với đúng timeout, request, handler=func | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-04` | Phân hoạch | request.method: P1 ('GET'); condition: P2 (True); tùy chọn đầy đủ | condition trả về True, truyền cache/key_prefix/server_timeout/headers | Gọi view đã wrap với GET request, *args, **kwargs | Gọi etag_cache_page với đầy đủ tham số ánh xạ | Đúng như kết quả mong đợi | **Pass** |
