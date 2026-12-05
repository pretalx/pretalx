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
- Mã unit: `V2-017`
- Tên unit: `HierarkeyMixin.save`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/forms/mixins.py`, dòng `113`–`147` · Độ phức tạp (CC): `9`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 113 |     def save(self, *args, **kwargs):
 114 |         """Saves all changed values to the database."""
 115 |         super().save(*args, **kwargs)
 116 |         for name in self.Meta.hierarkey_fields:
 117 |             field = self.fields.get(name)
 118 |             value = self.cleaned_data[name]
 119 |             if isinstance(value, UploadedFile):
 120 |                 # Delete old file
 121 |                 fname = self._s.get(name, as_type=File)
 122 |                 if fname:
 123 |                     try:
 124 |                         default_storage.delete(fname.name)
 125 |                     except OSError:
 126 |                         logger.exception("Deleting file %s failed.", fname.name)
 127 | 
 128 |                 # Create new file
 129 |                 newname = default_storage.save(self.get_new_filename(value.name), value)
 130 |                 value._name = newname  # noqa: SLF001 -- Django File internal
 131 |                 self._s.set(name, value)
 132 |             elif isinstance(value, File):
 133 |                 # file is unchanged
 134 |                 continue
 135 |             elif not value and isinstance(field, forms.FileField):
 136 |                 # file is deleted
 137 |                 fname = self._s.get(name, as_type=File)
 138 |                 if fname:
 139 |                     try:
 140 |                         default_storage.delete(fname.name)
 141 |                     except OSError:
 142 |                         logger.exception("Deleting file %s failed.", fname.name)
 143 |                 del self._s[name]
 144 |             elif value is None:
 145 |                 del self._s[name]
 146 |             elif self._s.get(name, as_type=type(value)) != value:
 147 |                 self._s.set(name, value)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def save(self, *args, **kwargs)`
- Đường dẫn import: `pretalx.common.forms.mixins`
- Thuộc lớp: `HierarkeyMixin(object)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, obj, attribute_name='settings', **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.Meta`, `self._s`, `self.cleaned_data`, `self.fields`, `self.get_new_filename`
- Hàm/phương thức được gọi: `default_storage.delete`, `default_storage.save`, `isinstance`, `logger.exception`, `self._s.get`, `self._s.set`, `self.fields.get`, `self.get_new_filename`, `super`, `super().save`, `type`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django import forms`
  - `from django.core.files import File`
  - `from django.core.files.storage import default_storage`
  - `from django.core.files.uploadedfile import UploadedFile`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.forms.mixins import HierarkeyMixin; HierarkeyMixin.save(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): logger.exception | phương thức lớp cha qua super() (thay bằng stub): super().save | phương thức/thuộc tính của self/cls (đối tượng giả): self.fields.get, self._s.get, self._s.set, self.get_new_filename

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

### V2-017 `HierarkeyMixin.save`
`common/forms/mixins.py:113-147` · phương thức · CC 9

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
