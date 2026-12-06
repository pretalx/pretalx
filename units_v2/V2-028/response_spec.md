# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-028` (`UploadView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/upload.py`

Dưới đây là đặc tả Input / Output của unit `UploadView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-028 `UploadView.post`
`api/views/upload.py:56-88` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.auth` | tham số `request` | Auth token | `has_any_write_permission()` ∈ `{True, False}`; `token` (str) |
| `request.data["file"]` | tham số `request` | UploadedFile / `None` | `None` hoặc đối tượng tệp có: `size` (int ≥ 0), `content_type` (str, có thể kèm `; charset=...`), `name` (str) |
| `self.allowed_types` | `self` | dict[str, tuple[str, ...]] | ánh xạ content_type → danh sách phần mở rộng cho phép |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not request.auth.has_any_write_permission()` | Raise `PermissionDenied` |
| `request.data.get("file")` rỗng / `None` | Raise `ValidationError("No file has been submitted.")` |
| `file_obj.size > settings.FILE_UPLOAD_DEFAULT_LIMIT` | Raise `ValidationError(str(SizeFileInput.get_size_warning()))` |
| `content_type` (sau khi tách `;`, strip, lower) không có trong `self.allowed_types` | Raise `ValidationError("Content type is not allowed.")` |
| `file_obj.name.lower()` không kết thúc bằng bất kỳ phần mở rộng hợp lệ nào | Raise `ValidationError('File name "<name>" has an invalid extension for type "<content_type>"')` |
| `content_type in IMAGE_UPLOAD_TYPES` và `validate_image(file_obj)` ném `DjangoValidationError` | Raise `ValidationError(e.message)` |
| Hợp lệ (ảnh hợp lệ hoặc tài liệu không phải ảnh) | Tạo `CachedFile`, lưu file, trả về `Response({"id": f"file:{cf.pk}"}, status=201)` |
