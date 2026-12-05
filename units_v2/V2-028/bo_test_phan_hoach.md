# V2-028 · `UploadView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/upload.py` (dòng 56–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_028_UploadView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``file_obj.size``, ``request.auth.has_any_write_permission()``, ``request.data["file"]``, ``file_obj.content_type``, ``file_obj.name` (phần mở rộng)`, `Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``file_obj.size``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.auth.has_any_write_permission()` | P1: `True` | P2: `False` → `PermissionDenied` | không có biên số (bool) |
| `request.data["file"]` | P1: có đối tượng file | P2: `None` / thiếu → `ValidationError` | không có biên số |
| `file_obj.size` | P1: `0 <= size <= FILE_UPLOAD_DEFAULT_LIMIT` | P2: `size > FILE_UPLOAD_DEFAULT_LIMIT` → `ValidationError` | `limit - 1`, `limit`, `limit + 1` |
| `file_obj.content_type` | P1: thuộc `allowed_types` và không phải ảnh (vd. `application/pdf`); P2: thuộc `allowed_types` và là ảnh (`image/png`, có thể kèm `; charset=...`) | P3: không thuộc `allowed_types` → `ValidationError` | không có biên số |
| `file_obj.name` (phần mở rộng) | P1: đuôi khớp `allowed_extensions` (không phân biệt hoa thường) | P2: đuôi không khớp → `ValidationError` | không có biên số |
| Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`) | P1: `validate_image` thành công | P2: `validate_image` ném `DjangoValidationError` → `ValidationError` | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-028-BB-01 | `write_permission`: P2 | `has_any_write_permission() == False` | `post(request)` | Raise `PermissionDenied` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-02 | `write_permission`: P1; `file`: P2 | `request.data = {}` | `post(request)` | Raise `ValidationError("No file has been submitted.")` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-03 | `file_obj.size`: P2 | `FILE_UPLOAD_DEFAULT_LIMIT = 1000` | `file.size = 5000` | Raise `ValidationError` (cảnh báo kích thước) | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-04 | `content_type`: P3 | `allowed_types = {"application/pdf": (".pdf",)}` | `content_type = "application/x-executable"` | Raise `ValidationError("Content type is not allowed.")` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-05 | `file_obj.name`: P2 | `allowed_types = {"application/pdf": (".pdf",)}` | `name = "doc.exe"`, `content_type = "application/pdf"` | Raise `ValidationError` báo sai phần mở rộng | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-06 | `content_type`: P2; ảnh: P2 | `content_type = "image/png"`, `validate_image` ném `DjangoValidationError("Bad image")` | `name = "pic.png"` | Raise `ValidationError("Bad image")` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-07 | `content_type`: P2; ảnh: P1 | `content_type = "IMAGE/PNG; charset=binary"`, `validate_image` hợp lệ | `name = "PIC.PNG"`, `size = 100` | `Response({"id": "file:<pk>"}, status=201)` | Đúng như kết quả mong đợi | Pass |
| V2-028-BB-08 | `content_type`: P1 (tài liệu PDF) | `content_type = "application/pdf"` | `name = "slides.pdf"`, `size = 500` | `Response({"id": "file:<pk>"}, status=201)` (không gọi `validate_image`) | Đúng như kết quả mong đợi | Pass |
