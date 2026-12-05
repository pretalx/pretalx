# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy đọc mã nguồn của **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 và viết **bảng đặc tả hành vi** cho unit đó.

- Dự án: **pretalx** (hệ thống quản lý hội nghị viết bằng Python và Django).
- Dự án không có sẵn tài liệu mô tả chi tiết cho từng hàm. Bạn cần đọc mã nguồn để rút ra **unit làm gì** (với đầu vào nào thì cho ra kết quả nào), **không** kể lại từng câu lệnh bên trong.

---

# 2. KHÁI NIỆM VÀ QUY ƯỚC

- **Unit (đơn vị kiểm thử)**: một hàm riêng lẻ, một phương thức của lớp (`class`), một thuộc tính tự tính (`@property` / `@cached_property`), hoặc hàm khởi tạo đối tượng (`__init__`).
- **Input**: chỉ gồm các dữ liệu **truyền từ bên ngoài vào** unit để quyết định kết quả (tuyệt đối **không** đưa biến cục bộ khai báo hoặc tính toán bên trong thân hàm vào bảng Input). Các nguồn Input hợp lệ gồm:
  - `tham số`: giá trị truyền trực tiếp trong dấu ngoặc của hàm/phương thức.
  - `self`: thuộc tính trạng thái đầu vào đã có sẵn trên đối tượng trước khi gọi.
  - `DB` / `cấu hình` / `request` / `môi trường`: dữ liệu hệ thống gắn trực tiếp với đối tượng/yêu cầu truyền vào (ví dụ sự kiện, thời gian hiện tại, ngôn ngữ).
- **Kiểu dữ liệu & định dạng chuẩn trong bảng Input**: luôn ghi rõ kiểu cụ thể (`int`, `float` / `Decimal` 2 chữ số sau dấu phẩy, `str`, `bool`, `list`/`set`/`dict`, `date` dạng `YYYY-MM-DD`, `datetime` dạng `YYYY-MM-DD HH:MM:SS`, `Enum`, `Model` hoặc `None`).
- **Miền giá trị**: các nhóm giá trị mà unit xử lý khác nhau (ví dụ: không có giá trị `None`, chuỗi rỗng, nhỏ hơn 0, bằng 0, lớn hơn 0; hoặc trước hạn chót, đúng hạn chót, quá hạn chót). Đây là cơ sở để chia nhóm kiểm thử hộp đen ở bước sau.
- **Output**: mọi kết quả có thể xảy ra ứng với từng điều kiện của Input, gồm:
  - Giá trị hàm trả về.
  - Lỗi (ngoại lệ) được ném ra (ghi rõ tên lỗi, ví dụ `ValidationError`, `Http404`, `KeyError`).
  - Thay đổi dữ liệu bên ngoài (ghi vào cơ sở dữ liệu, sửa thuộc tính, gửi email).
- **Precondition**: điều kiện bắt buộc phải thỏa trước khi gọi unit (nếu có).
- **Thứ tự ưu tiên**: các dòng trong bảng Output phải phủ hết mọi trường hợp có thể xảy ra. Nếu nhiều dòng cùng thỏa một lúc, **dòng đứng trước được ưu tiên áp dụng**.
- **Ký hiệu thống nhất**:
  - `"rỗng"`: các giá trị mang nghĩa trống hoặc sai giống nhau khi unit kiểm tra (`None`, `""`, `[]`, `0`).
  - `"—"`: không áp dụng hoặc không cần tách thêm.
  - Rút gọn thông báo dài bằng `"…"` khi phần sau không làm đổi kết quả phân biệt.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin unit
- Mã unit: `V2-028`
- Tên unit: `UploadView.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/upload.py`, dòng `56`–`88` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  38 |     @extend_schema(
  39 |         operation_id="File upload",
  40 |         description="Upload a file (image, PDF or office document) for temporary "
  41 |         "storage. Allowed file types match the web interface: images (PNG, JPEG, "
  42 |         "GIF, WebP), PDF, office documents (DOC, DOCX, XLS, XLSX, PPT, PPTX, ODT, "
  43 |         "ODS, ODP, RTF, TXT, CSV), and ZIP archives.",
  44 |         request={
  45 |             "multipart/form-data": {
  46 |                 "type": "object",
  47 |                 "properties": {"file": {"type": "string", "format": "binary"}},
  48 |             }
  49 |         },
  50 |         responses={
  51 |             201: FileResponseSerializer,
  52 |             400: {"type": "object", "description": "Validation error"},
  53 |         },
  54 |         tags=["file-uploads"],
  55 |     )
  56 |     def post(self, request):
  57 |         if not request.auth.has_any_write_permission():
  58 |             raise PermissionDenied
  59 |         file_obj = request.data.get("file")
  60 |         if not file_obj:
  61 |             raise ValidationError("No file has been submitted.")
  62 |         if file_obj.size > settings.FILE_UPLOAD_DEFAULT_LIMIT:
  63 |             raise ValidationError(str(SizeFileInput.get_size_warning()))
  64 |         # ignore e.g. "; charset=…"
  65 |         content_type = file_obj.content_type.split(";")[0].strip().lower()
  66 |         if not (allowed_extensions := self.allowed_types.get(content_type)):
  67 |             raise ValidationError("Content type is not allowed.")
  68 |         if not any(file_obj.name.lower().endswith(ext) for ext in allowed_extensions):
  69 |             raise ValidationError(
  70 |                 f'File name "{file_obj.name}" has an invalid extension for type "{content_type}"'
  71 |             )
  72 | 
  73 |         if content_type in IMAGE_UPLOAD_TYPES:
  74 |             try:
  75 |                 validate_image(file_obj)
  76 |             except DjangoValidationError as e:
  77 |                 raise ValidationError(e.message) from None
  78 | 
  79 |         cf = CachedFile.objects.create(
  80 |             expires=now() + dt.timedelta(days=1),
  81 |             timestamp=now(),
  82 |             filename=file_obj.name,
  83 |             content_type=content_type,
  84 |             session_key=f"api-upload-{request.auth.token}",
  85 |         )
  86 |         cf.file.save(file_obj.name, file_obj, save=False)
  87 |         cf.save(update_fields=("file",))
  88 |         return Response({"id": f"file:{cf.pk}"}, status=201)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request)`
- Đường dẫn import: `pretalx.api.views.upload`
- Decorator: `extend_schema(operation_id='File upload', description='Upload a file (image, PDF or office document) for temporary storage. Allowed file types match the web interface: images (PNG, JPEG, GIF, WebP), PDF, office documents (DOC, DOCX, XLS, XLSX, PPT, PPTX, ODT, ODS, ODP, RTF, TXT, CSV), and ZIP archives.', request={'multipart/form-data': {'type': 'object', 'properties': {'file': {'type': 'string', 'format': 'binary'}}}}, responses={201: FileResponseSerializer, 400: {'type': 'object', 'description': 'Validation error'}}, tags=['file-uploads'])`
- Thuộc lớp: `UploadView(APIView)`
- Thuộc tính `self` được đọc/gán: `self.allowed_types`
- Hàm/phương thức được gọi: `CachedFile.objects.create`, `Response`, `SizeFileInput.get_size_warning`, `ValidationError`, `any`, `cf.file.save`, `cf.save`, `dt.timedelta`, `extend_schema`, `file_obj.content_type.split`, `file_obj.content_type.split(';')[0].strip`, `file_obj.content_type.split(';')[0].strip().lower`, `file_obj.name.lower`, `file_obj.name.lower().endswith`, `now`, `request.auth.has_any_write_permission`, `request.data.get`, `self.allowed_types.get`, `str`, `validate_image`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from django.core.exceptions import ValidationError as DjangoValidationError`
  - `from django.utils.timezone import now`
  - `from pretalx.api.documentation import extend_schema`
  - `from pretalx.common.files import IMAGE_UPLOAD_TYPES`
  - `from pretalx.common.forms.fields import SizeFileInput`
  - `from pretalx.common.image import validate_image`
  - `from pretalx.common.models import CachedFile`
  - `from rest_framework.exceptions import PermissionDenied`
  - `from rest_framework.exceptions import ValidationError`
  - `from rest_framework.response import Response`
  - `import datetime as dt`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.api.views.upload import UploadView; UploadView.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): extend_schema, validate_image, SizeFileInput.get_size_warning | truy cập CSDL qua ORM/transaction (thay bằng stub): CachedFile.objects.create | phương thức/thuộc tính của self/cls (đối tượng giả): self.allowed_types.get | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.data.get, request.auth.has_any_write_permission

---

# 4. YÊU CẦU ĐỐI VỚI ĐẶC TẢ

1. Mô tả **unit làm gì**, tuyệt đối **không** nhắc tới số dòng lệnh, tên biến tạm bên trong hàm, hay câu lệnh `if`/`else`.
2. Liệt kê **đầy đủ** các biến đầu vào truyền từ bên ngoài vào bảng **Input** (kèm đúng kiểu dữ liệu); **không** đưa biến cục bộ khai báo bên trong thân hàm vào bảng Input.
3. Mỗi dòng ở bảng **Output** phải rõ điều kiện và rõ kết quả; không viết chung chung như *"xử lý bình thường"* hay *"tùy trường hợp"*.
4. Nếu khi đọc mã phát hiện **điểm bất thường nghi ngờ có lỗi** (ví dụ: không kiểm tra giá trị `None`, có thể văng lỗi `KeyError`/`TypeError`, hoặc xử lý trái với thông báo mô tả), ghi rõ vào mục **Ghi chú**.
5. Viết tiếng Việt rõ ràng, mạch lạc; giữ nguyên tên biến/trường/lỗi của Python trong cặp dấu `` `...` ``.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc chữ ký hàm, toàn bộ mã nguồn ở mục 3.2 và ngữ cảnh ở mục 3.3.
2. Ghi lại mọi nguồn dữ liệu unit đọc vào để lập bảng **Input** và chia rõ miền giá trị của từng nguồn.
3. Lần theo logic từ trên xuống dưới để lập bảng **Output** gồm từng điều kiện và kết quả tương ứng theo đúng thứ tự ưu tiên.
4. Kiểm tra lại xem còn tổ hợp đầu vào nào bị sót hoặc trùng lặp không; ghi các lưu ý hoặc lỗi nghi ngờ vào mục **Ghi chú**.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

Trình bày đúng mẫu sau:

### V2-028 `UploadView.post`
`api/views/upload.py:56-88` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ... | ... | ... | ... |

**Output**: <kiểu trả về hoặc mô tả ngắn>

| Điều kiện | Kết quả |
|---|---|
| ... | ... |

**Precondition / Ghi chú** (chỉ ghi nếu có Precondition, điểm bất thường, hoặc tác dụng phụ):
- ...

---

# 7. LƯU Ý

- Chỉ suy luận từ mã nguồn và ngữ cảnh được cấp ở mục 3; không tự đoán thêm chức năng không có trong mã.
- Không tham khảo hoặc nhắc tới bộ test có sẵn của dự án (`src/tests/`).
