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
- Mã unit: `V2-007`
- Tên unit: `ProfilePictureField.clean`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/forms/fields.py`, dòng `291`–`350` · Độ phức tạp (CC): `12`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 291 |     def clean(self, value, initial=None):
 292 |         if not isinstance(value, dict):
 293 |             return None
 294 | 
 295 |         action = value.get("action", "keep")
 296 |         file = value.get("file")
 297 | 
 298 |         if action == "keep":
 299 |             if self.required and not self.current_picture:
 300 |                 raise ValidationError(
 301 |                     _("Please provide a profile picture!"), code="required"
 302 |                 )
 303 |             return None
 304 | 
 305 |         if action == "remove":
 306 |             if self.required:
 307 |                 raise ValidationError(
 308 |                     _("Please provide a profile picture!"), code="required"
 309 |                 )
 310 |             return False
 311 | 
 312 |         if action.startswith("select_"):
 313 |             if self.upload_only:
 314 |                 raise ValidationError(_("Invalid picture selection."), code="invalid")
 315 |             pk_str = action[len("select_") :]
 316 |             try:
 317 |                 pk = int(pk_str)
 318 |             except (ValueError, TypeError):
 319 |                 raise ValidationError(
 320 |                     _("Invalid picture selection."), code="invalid"
 321 |                 ) from None
 322 |             try:
 323 |                 return ProfilePicture.objects.get(pk=pk, user=self.user)
 324 |             except ProfilePicture.DoesNotExist:
 325 |                 raise ValidationError(
 326 |                     _("Invalid picture selection."), code="invalid"
 327 |                 ) from None
 328 | 
 329 |         if action == "upload":
 330 |             if not file:
 331 |                 raise ValidationError(_("No file was uploaded."), code="required")
 332 |             extension = Path(file.name).suffix.lower()
 333 |             valid_type = (
 334 |                 extension in IMAGE_EXTENSIONS
 335 |                 and file.content_type in self.ALLOWED_TYPES
 336 |             )
 337 |             if not valid_type:
 338 |                 raise ValidationError(
 339 |                     _("Please upload an image file (JPG, PNG, GIF, or WebP)."),
 340 |                     code="invalid",
 341 |                 )
 342 |             if file.size > self.MAX_SIZE:
 343 |                 raise ValidationError(
 344 |                     _("Please do not upload files larger than {size}!").format(
 345 |                         size="10 MB"
 346 |                     ),
 347 |                     code="invalid",
 348 |                 )
 349 |             validate_image(file)
 350 |             return file
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def clean(self, value, initial=None)`
- Đường dẫn import: `pretalx.common.forms.fields`
- Thuộc lớp: `ProfilePictureField(FileField)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, user=None, current_picture=None, upload_only=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.ALLOWED_TYPES`, `self.MAX_SIZE`, `self.current_picture`, `self.required`, `self.upload_only`, `self.user`
- Hàm/phương thức được gọi: `Path`, `Path(file.name).suffix.lower`, `ProfilePicture.objects.get`, `ValidationError`, `_`, `_('Please do not upload files larger than {size}!').format`, `action.startswith`, `int`, `isinstance`, `len`, `validate_image`, `value.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.forms import ValidationError`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pathlib import Path`
  - `from pretalx.common.files import IMAGE_EXTENSIONS`
  - `from pretalx.common.image import validate_image`
  - `from pretalx.person.models import ProfilePicture`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.forms.fields import ProfilePictureField; ProfilePictureField.clean(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): validate_image | truy cập CSDL qua ORM/transaction (thay bằng stub): ProfilePicture.objects.get | gọi trên tham số đầu vào (driver truyền đối tượng giả): value.get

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

### V2-007 `ProfilePictureField.clean`
`common/forms/fields.py:291-350` · phương thức · CC 12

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
