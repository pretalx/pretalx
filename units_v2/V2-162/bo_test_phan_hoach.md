# V2-162 · `conditional_cache_page` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/cache.py` (dòng 27–68)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_162_conditional_cache_page.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.method``, ``condition``, ``timeout`, `cache`, `key_prefix`, `server_timeout`, `headers``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.method` | P1: `"GET"` → kiểm tra `condition` rồi cache; P2: khác `"GET"` (VD: `"POST"`, `"DELETE"`) → gọi trực tiếp `func` không qua cache | Không có | không có biên số – chỉ phân hoạch |
| `condition` | P1: `None` → dùng `etag_cache_page`; P2: hàm trả về `True` → dùng `etag_cache_page`; P3: hàm trả về `False` → bỏ qua cache, gọi trực tiếp `func` | Không có | không có biên số – chỉ phân hoạch |
| `timeout`, `cache`, `key_prefix`, `server_timeout`, `headers` | P1: các tham số mặc định (`None`) hoặc có giá trị cụ thể → truyền đúng tên tham số cho `etag_cache_page` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-162-BB-01 | `request.method`: P2 (`"POST"`); `condition`: P2 | `etag_cache_page` được stub; `condition` ghi nhận lời gọi | Gọi view đã wrap với `POST` request | Gọi trực tiếp `func`, không gọi `condition` và không gọi `etag_cache_page` | Đúng như kết quả mong đợi | Pass |
| V2-162-BB-02 | `request.method`: P1 (`"GET"`); `condition`: P3 (trả về `False`) | `condition = lambda req, *a, **kw: False` | Gọi view đã wrap với `GET` request | Bỏ qua cache, gọi trực tiếp `func`, không gọi `etag_cache_page` | Đúng như kết quả mong đợi | Pass |
| V2-162-BB-03 | `request.method`: P1 (`"GET"`); `condition`: P1 (`None`) | `condition=None`, stub `etag_cache_page` | Gọi view đã wrap với `GET` request | Gọi `etag_cache_page` với đúng `timeout`, `request`, `handler=func` | Đúng như kết quả mong đợi | Pass |
| V2-162-BB-04 | `request.method`: P1 (`"GET"`); `condition`: P2 (trả về `True`); tùy chọn đầy đủ | `condition = lambda req, *a, **kw: True`, truyền `cache`, `key_prefix`, `server_timeout`, `headers` | Gọi view đã wrap với `GET` request và `*args`, `**kwargs` | Gọi `etag_cache_page` với đầy đủ tham số ánh xạ (`cache_alias=cache`, `request_args=args`, `request_kwargs=kwargs`, ...) | Đúng như kết quả mong đợi | Pass |
