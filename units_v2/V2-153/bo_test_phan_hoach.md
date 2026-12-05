# V2-153 · `CachedFile.build_absolute_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/file.py` (dòng 59–69)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_153_CachedFile_build_absolute_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``file_field``, ``request``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `file_field` | P1: truthy và có thuộc tính `.url` hợp lệ; P2: falsy (`None`, `""`) → trả về `None`; P3: truthy nhưng truy cập `.url` phát sinh `AttributeError` hoặc `ValueError` → trả về `None` | Không có (mọi trường hợp đều được xử lý an toàn) | không có biên số – chỉ phân hoạch |
| `request` | P1: đối tượng HTTP request có `build_absolute_uri(url)` → trả về URL tuyệt đối; P2: `None` → trả về `None` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-153-BB-01 | `file_field`: P1; `request`: P1 | `file_field.url = '/media/test.pdf'`, `request` có `build_absolute_uri` | `CachedFile.build_absolute_url(file_field, request)` | `'https://example.com/media/test.pdf'` | Đúng như kết quả mong đợi | Pass |
| V2-153-BB-02 | `file_field`: P2 (`None`); `request`: P1 | `request` hợp lệ | `CachedFile.build_absolute_url(None, request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-153-BB-03 | `file_field`: P2 (`""`); `request`: P1 | `request` hợp lệ | `CachedFile.build_absolute_url("", request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-153-BB-04 | `file_field`: P3 (`AttributeError`); `request`: P1 | `file_field = object()` không có `.url` | `CachedFile.build_absolute_url(file_field, request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-153-BB-05 | `file_field`: P3 (`ValueError`); `request`: P1 | `file_field.url` ném `ValueError` (chưa gắn tệp) | `CachedFile.build_absolute_url(file_field, request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-153-BB-06 | `file_field`: P1; `request`: P2 (`None`) | `file_field.url = '/media/test.pdf'` | `CachedFile.build_absolute_url(file_field, None)` | `None` | Đúng như kết quả mong đợi | Pass |
