# Kiểm thử Hộp đen hợp nhất — V2-028 (`UploadView.post`)

- **File nguồn:** `src/pretalx/api/views/upload.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_028_UploadView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Kích thước tệp (file_obj.size) | Số nguyên (bước nhảy 1) | 500 byte | Biên dưới: 0, 1 byte (không thể < 0); Biên trên: limit - 1, limit, limit + 1 (999, 1000, 1001 byte với limit = 1000) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Quyền ghi API (has_any_write_permission), Tệp tải lên (request.data['file']), Loại nội dung (file_obj.content_type), Phần mở rộng tên tệp (file_obj.name), Nội dung ảnh (khi là loại ảnh).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền ghi API (has_any_write_permission) | P1: Có quyền (True) | P2: Không có quyền (False) → PermissionDenied |
| Tệp tải lên (request.data['file']) | P1: có đối tượng tệp | P2: None hoặc thiếu → ValidationError |
| Kích thước tệp (file_obj.size) | P1: từ 0 đến FILE_UPLOAD_DEFAULT_LIMIT | P2: lớn hơn FILE_UPLOAD_DEFAULT_LIMIT → ValidationError |
| Loại nội dung (file_obj.content_type) | P1: thuộc loại cho phép và không phải ảnh (vd application/pdf); P2: thuộc loại cho phép và là ảnh (vd image/png, có thể kèm ; charset=...) | P3: không thuộc loại cho phép → ValidationError |
| Phần mở rộng tên tệp (file_obj.name) | P1: đuôi khớp loại nội dung (không phân biệt hoa thường) | P2: đuôi không khớp → ValidationError |
| Nội dung ảnh (khi là loại ảnh) | P1: kiểm tra ảnh hợp lệ | P2: ảnh lỗi (validate_image báo lỗi) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
| `V2-028-BB-12` | Biên | file_obj.size = 0 (min hợp lệ, không thể < 0) | FILE_UPLOAD_DEFAULT_LIMIT = 1000, PDF hợp lệ | size = 0 | Response({'id': 'file:...'}, status=201) | Đúng như kết quả mong đợi | **Pass** |
| `V2-028-BB-13` | Cận biên | file_obj.size = 1 (min + 1) | FILE_UPLOAD_DEFAULT_LIMIT = 1000, PDF hợp lệ | size = 1 | Response({'id': 'file:...'}, status=201) | Đúng như kết quả mong đợi | **Pass** |
