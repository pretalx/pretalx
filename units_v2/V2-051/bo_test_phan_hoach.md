# V2-051 · `validate_image` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 42–73)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_051_validate_image.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``f``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `f` | P1: `None` → trả về `None`; P2: đối tượng có `temporary_file_path()` trỏ tới ảnh hợp lệ; P3: đối tượng có `read()` và `seek()` (reset về 0 trước và sau verify) với ảnh hợp lệ; P4: đối tượng có `read()` nhưng không có `seek()` với ảnh hợp lệ; P5: `dict` `{"content": bytes}` với ảnh hợp lệ | P6: ảnh gây `DecompressionBombError`/`DecompressionBombWarning` → `ValidationError` (quá nhiều pixel); P7: nội dung không phải ảnh / ảnh hỏng → `ValidationError` (invalid/corrupted image) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-051-BB-01 | f: P1 | — | `f=None` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-02 | f: P2 | `_open_image` trả về ảnh hợp lệ | `f` có `temporary_file_path() -> "/tmp/a.png"` | Trả về `None`, gọi `verify()` | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-03 | f: P3 | `_open_image` trả về ảnh hợp lệ | `f` là `BytesIO(b"img")` (có `read` và `seek`) | Trả về `None`, `f.seek(0)` được gọi trước và sau verify | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-04 | f: P4 | `_open_image` trả về ảnh hợp lệ | `f` chỉ có `read()`, không có `seek` | Trả về `None`, không lỗi khi thiếu `seek` | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-05 | f: P5 | `_open_image` trả về ảnh hợp lệ | `f={"content": b"img"}` | Trả về `None`, đọc bytes từ `f["content"]` | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-06 | f: P6 | `_open_image` ném `Image.DecompressionBombError` | `f={"content": b"huge"}` | Ném `ValidationError` chứa `"very large number of pixels"` | Đúng như kết quả mong đợi | Pass |
| V2-051-BB-07 | f: P7 | `_open_image` ném `OSError("bad")` | `f={"content": b"not-img"}` | Ném `ValidationError` chứa `"Upload a valid image"` | Đúng như kết quả mong đợi | Pass |
