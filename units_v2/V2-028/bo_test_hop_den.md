# Bộ kiểm thử Hộp đen hợp nhất — V2-028 (`UploadView.post`)

- **File nguồn:** `src/pretalx/api/views/upload.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_028_UploadView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `file_obj.size` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `limit - 1`, `limit`, `limit + 1`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.auth.has_any_write_permission()`, `request.data['file']`, `file_obj.content_type`, `file_obj.name (phần mở rộng)`, `Nội dung ảnh (khi là IMAGE_UPLOAD_TYPES)`, `request.data["file"]`, ``file_obj.name` (phần mở rộng)`, `Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.auth.has_any_write_permission()` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True | P2: False → PermissionDenied | Không có biên số – chỉ phân hoạch |
| `request.data['file']` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: có đối tượng file | P2: None / thiếu → ValidationError | không có biên số |
| `file_obj.size` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 <= size <= FILE_UPLOAD_DEFAULT_LIMIT | P2: size > FILE_UPLOAD_DEFAULT_LIMIT → ValidationError | `limit - 1`, `limit`, `limit + 1` |
| `file_obj.content_type` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: thuộc allowed_types và không phải ảnh (vd. application/pdf); P2: thuộc allowed_types và là ảnh (image/png, có thể kèm ; charset=...) | P3: không thuộc allowed_types → ValidationError | Không có biên số – chỉ phân hoạch |
| `file_obj.name (phần mở rộng)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đuôi khớp allowed_extensions (không phân biệt hoa thường) | P2: đuôi không khớp → ValidationError | không có biên số |
| `Nội dung ảnh (khi là IMAGE_UPLOAD_TYPES)` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: validate_image thành công | P2: validate_image ném DjangoValidationError → ValidationError | không có biên số |
| `request.data["file"]` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| ``file_obj.name` (phần mở rộng)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| `Nội dung ảnh (khi là `IMAGE_UPLOAD_TYPES`)` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-028-BB-01` | Phân hoạch | write_permission: P2 | has_any_write_permission() == False | post(request) | Raise PermissionDenied | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-02` | Phân hoạch | write_permission: P1; file: P2 | request.data = {} | post(request) | Raise ValidationError('No file has been submitted.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-03` | Phân hoạch | file_obj.size: P2 | FILE_UPLOAD_DEFAULT_LIMIT = 1000 | file.size = 5000 | Raise ValidationError (cảnh báo kích thước) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-04` | Phân hoạch | content_type: P3 | allowed_types = {'application/pdf': ('.pdf',)} | content_type = 'application/x-executable' | Raise ValidationError('Content type is not allowed.') | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-05` | Phân hoạch | file_obj.name: P2 | allowed_types = {'application/pdf': ('.pdf',)} | name = 'doc.exe', content_type = 'application/pdf' | Raise ValidationError báo sai phần mở rộng | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-06` | Phân hoạch | content_type: P2; ảnh: P2 | content_type = 'image/png', validate_image ném DjangoValidationError('Bad image') | name = 'pic.png' | Raise ValidationError('Bad image') | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-07` | Phân hoạch | content_type: P2; ảnh: P1 | content_type = 'IMAGE/PNG; charset=binary', validate_image hợp lệ | name = 'PIC.PNG', size = 100 | Response({'id': 'file:<pk>'}, status=201) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-08` | Phân hoạch | content_type: P1 (tài liệu PDF) | content_type = 'application/pdf' | name = 'slides.pdf', size = 500 | Response({'id': 'file:<pk>'}, status=201) (không gọi validate_image) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-09` | Cận biên | file_obj.size = limit - 1 (999) | FILE_UPLOAD_DEFAULT_LIMIT = 1000, PDF hợp lệ | size = 999 | Response({'id': 'file:...'}, status=201) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-10` | Biên | file_obj.size = limit (1000, max hợp lệ) | FILE_UPLOAD_DEFAULT_LIMIT = 1000, PDF hợp lệ | size = 1000 | Response({'id': 'file:...'}, status=201) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-11` | Cận biên | file_obj.size = limit + 1 (1001, vượt giới hạn) | FILE_UPLOAD_DEFAULT_LIMIT = 1000, PDF hợp lệ | size = 1001 | Raise ValidationError (cảnh báo kích thước) | Đúng như kết quả mong đợi | **Pass** |
