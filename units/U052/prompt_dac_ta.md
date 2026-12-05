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
- Mã unit: `U052`
- Tên unit: `process_image`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/image.py`, dòng `124`–`184` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 124 | def process_image(*, image, generate_thumbnail=False):
 125 |     """
 126 |     This function receives an image that has been uploaded, and processes it
 127 |     by reducing its file size and stripping its metadata.
 128 |     All images are converted to WebP.
 129 |     """
 130 |     try:
 131 |         img = load_img(image)
 132 |     except Exception:  # noqa: BLE001 -- worker must not crash
 133 |         # We keep the file rather than deleting user data, but we only ever
 134 |         # serve it as image data type to be safe against e.g. XSS.
 135 |         logger.exception("Failed to process image %s, leaving it in place", image.name)
 136 |         return
 137 |     if not img:
 138 |         if not isinstance(image.field, models.ImageField):
 139 |             return
 140 |         # An image was loaded successfully but is empty / not in an allowed
 141 |         # format, so we delete it.
 142 |         instance = image.instance
 143 |         fields = [image]
 144 |         update_fields = [image.field.name]
 145 |         for size in THUMBNAIL_SIZES:
 146 |             thumbnail_field_name = get_thumbnail_field_name(image, size)
 147 |             try:
 148 |                 instance._meta.get_field(thumbnail_field_name)
 149 |             except FieldDoesNotExist:
 150 |                 continue
 151 |             thumbnail = getattr(instance, thumbnail_field_name)
 152 |             if thumbnail:
 153 |                 fields.append(thumbnail)
 154 |                 update_fields.append(thumbnail_field_name)
 155 |         try:
 156 |             for field in fields:
 157 |                 field.delete(save=False)
 158 |             instance.save(update_fields=update_fields)
 159 |         except Exception:
 160 |             logger.exception("Failed to delete undecodable image %s", image.name)
 161 |         return
 162 |     from PIL import ExifTags, Image, ImageOps  # noqa: PLC0415 -- slow import
 163 | 
 164 |     # We downscale FIRST and then operate on the smaller image to prevent memory issues
 165 |     max_size = (settings.IMAGE_DEFAULT_MAX_WIDTH, settings.IMAGE_DEFAULT_MAX_HEIGHT)
 166 |     if img.getexif().get(ExifTags.Base.Orientation) in (5, 6, 7, 8):
 167 |         max_size = max_size[::-1]
 168 |     img.thumbnail(max_size, resample=Image.Resampling.LANCZOS)
 169 |     ImageOps.exif_transpose(img, in_place=True)
 170 | 
 171 |     # Overwrite the original image with the processed, converted image
 172 |     path = Path(image.path)
 173 |     save_path = path.with_suffix(".webp")
 174 | 
 175 |     image_field = getattr(image.instance, image.field.name)
 176 |     if not _save_image_as_webp(img, image_field, save_path.name, source=image):
 177 |         return
 178 |     if save_path != path:
 179 |         with suppress(Exception):
 180 |             path.unlink()
 181 | 
 182 |     if generate_thumbnail:
 183 |         for size in THUMBNAIL_SIZES:
 184 |             create_thumbnail(image, size, processed_img=img)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def process_image(*, image, generate_thumbnail=False)`
- Đường dẫn import: `pretalx.common.image`
- Hàm/phương thức được gọi: `ImageOps.exif_transpose`, `Path`, `_save_image_as_webp`, `create_thumbnail`, `field.delete`, `fields.append`, `get_thumbnail_field_name`, `getattr`, `img.getexif`, `img.getexif().get`, `img.thumbnail`, `instance._meta.get_field`, `instance.save`, `isinstance`, `load_img`, `logger.exception`, `path.unlink`, `path.with_suffix`, `suppress`, `update_fields.append`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from contextlib import suppress`
  - `from django.conf import settings`
  - `from django.core.exceptions import FieldDoesNotExist`
  - `from django.db import models`
  - `from pathlib import Path`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U052 `process_image`
`common/image.py:124-184` · hàm · CC 14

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
