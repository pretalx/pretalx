# V2-281 · `get_htmx_current_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/helpers.py` (dòng 35–42)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_281_get_htmx_current_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.headers["HX-Current-URL"]``, ``request.is_secure()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.headers["HX-Current-URL"]` | P1: URL cùng host & scheme, không có query → trả về `path`; P2: URL cùng host & scheme, có query → trả về `path?query` | P3: thiếu header hoặc chuỗi rỗng `""` → `None`; P4: URL khác host → `None`; P5: URL dùng `http://` khi `request.is_secure()=True` → `None` | không có biên số – chỉ phân hoạch |
| `request.is_secure()` | P1: `False` (cho phép http/https); P2: `True` (chỉ cho phép https) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-281-BB-01 | `HX-Current-URL`: P1; `is_secure`: P1 | `host="example.com"`, `is_secure=False` | `HX-Current-URL="http://example.com/orga/events/"` | Trả về `"/orga/events/"` | Đúng như kết quả mong đợi | Pass |
| V2-281-BB-02 | `HX-Current-URL`: P2; `is_secure`: P2 | `host="example.com"`, `is_secure=True` | `HX-Current-URL="https://example.com/orga/events/?page=2&q=test"` | Trả về `"/orga/events/?page=2&q=test"` | Đúng như kết quả mong đợi | Pass |
| V2-281-BB-03 | `HX-Current-URL`: P3 | `host="example.com"`, `is_secure=False` | `headers={}` (thiếu `HX-Current-URL`) | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-281-BB-04 | `HX-Current-URL`: P4 | `host="example.com"`, `is_secure=False` | `HX-Current-URL="http://evil.com/phish"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-281-BB-05 | `HX-Current-URL`: P5; `is_secure`: P2 | `host="example.com"`, `is_secure=True` | `HX-Current-URL="http://example.com/orga/"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
