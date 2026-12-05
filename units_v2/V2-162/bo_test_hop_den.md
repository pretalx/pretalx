# Kiểm thử Hộp đen hợp nhất — V2-162 (`conditional_cache_page`)

- **File nguồn:** `src/pretalx/common/views/cache.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_162_conditional_cache_page.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.method | P1: 'GET' → kiểm tra condition rồi cache; P2: khác 'GET' (POST, DELETE...) → gọi trực tiếp func | Không có |
| Condition | P1: None → dùng etag_cache_page; P2: hàm trả về True → dùng etag_cache_page; P3: hàm trả về False → gọi trực tiếp func | Không có |
| Timeout, cache, key_prefix, server_timeout, headers | P1: mặc định hoặc giá trị cụ thể → truyền tiếp cho etag_cache_page | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-162-BB-01` | Phân hoạch | request.method: P2 ('POST'); condition: P2 | etag_cache_page được stub | Gọi view đã wrap với POST request | Gọi trực tiếp func, không gọi condition và etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-02` | Phân hoạch | request.method: P1 ('GET'); condition: P3 (False) | condition trả về False | Gọi view đã wrap với GET request | Bỏ qua cache, gọi trực tiếp func, không gọi etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-03` | Phân hoạch | request.method: P1 ('GET'); condition: P1 (None) | condition=None; stub etag_cache_page | Gọi view đã wrap với GET request | Gọi etag_cache_page với đúng timeout, request, handler=func | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-04` | Phân hoạch | request.method: P1 ('GET'); condition: P2 (True); tùy chọn đầy đủ | condition trả về True, truyền cache/key_prefix/server_timeout/headers | Gọi view đã wrap với GET request, *args, **kwargs | Gọi etag_cache_page với đầy đủ tham số ánh xạ | Đúng như kết quả mong đợi | **Pass** |
