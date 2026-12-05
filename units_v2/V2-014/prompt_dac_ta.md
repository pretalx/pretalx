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
- Mã unit: `V2-014`
- Tên unit: `RequestRequire.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/cfp/forms.py`, dòng `103`–`158` · Độ phức tạp (CC): `10`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 103 |     def __init__(self, *args, **kwargs):
 104 |         super().__init__(*args, **kwargs)
 105 |         count_in = self.event.cfp.settings["count_length_in"]
 106 |         for key in self.Meta.request_require:
 107 |             visibility = self.event.cfp.fields.get(key, default_fields()[key])[
 108 |                 "visibility"
 109 |             ]
 110 |             if visibility == "do_not_ask":
 111 |                 self.fields.pop(key, None)
 112 |             elif field := self.fields.get(key):
 113 |                 field.required = visibility == "required"
 114 |                 field.widget.is_required = field.required
 115 |                 min_value = self.event.cfp.fields.get(key, {}).get("min_length")
 116 |                 max_value = self.event.cfp.fields.get(key, {}).get("max_length")
 117 |                 if min_value or max_value:
 118 |                     if min_value:
 119 |                         field.widget.attrs["data-minlength"] = min_value
 120 |                     if max_value:
 121 |                         field.widget.attrs["data-maxlength"] = max_value
 122 |                     field.widget.attrs["data-count-in"] = count_in
 123 |                     field.validators.append(
 124 |                         partial(
 125 |                             self.validate_field_length,
 126 |                             min_length=min_value,
 127 |                             max_length=max_value,
 128 |                             count_in=count_in,
 129 |                         )
 130 |                     )
 131 |                     field.original_help_text = getattr(field, "original_help_text", "")
 132 |                     field.added_help_text = self.get_help_text(
 133 |                         "", min_value, max_value, count_in
 134 |                     )
 135 |                     field.help_text = (
 136 |                         field.original_help_text + " " + field.added_help_text
 137 |                     )
 138 |         if field := self.fields.get("tags"):
 139 |             min_number, max_number = self.event.cfp.tag_limits
 140 |             field.original_help_text = getattr(
 141 |                 field, "original_help_text", field.help_text or ""
 142 |             )
 143 |             if min_number or max_number:
 144 |                 field.validators.append(
 145 |                     partial(
 146 |                         self.validate_tag_count,
 147 |                         min_number=min_number,
 148 |                         max_number=max_number,
 149 |                     )
 150 |                 )
 151 |                 field.added_help_text = self.get_tag_help_text(
 152 |                     "", min_number, max_number
 153 |                 )
 154 |                 field.help_text = (
 155 |                     field.original_help_text + " " + field.added_help_text
 156 |                 ).strip()
 157 |             elif field.original_help_text:
 158 |                 field.help_text = field.original_help_text
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, **kwargs)`
- Đường dẫn import: `pretalx.cfp.forms`
- Thuộc lớp: `RequestRequire(object)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.Meta`, `self.event`, `self.fields`, `self.get_help_text`, `self.get_tag_help_text`, `self.validate_field_length`, `self.validate_tag_count`
- Hàm/phương thức được gọi: `(field.original_help_text + ' ' + field.added_help_text).st…`, `default_fields`, `field.validators.append`, `getattr`, `partial`, `self.event.cfp.fields.get`, `self.event.cfp.fields.get(key, {}).get`, `self.fields.get`, `self.fields.pop`, `self.get_help_text`, `self.get_tag_help_text`, `super`, `super().__init__`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from functools import partial`
  - `from pretalx.submission.models.cfp import default_fields`
- Phụ thuộc môi trường: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.cfp.forms import RequestRequire; RequestRequire.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): default_fields | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self.fields.get, self.event.cfp.fields.get, self.fields.pop, self.get_tag_help_text, self.event.cfp.fields.get(key, {}).get, self.get_help_text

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

### V2-014 `RequestRequire.__init__`
`cfp/forms.py:103-158` · hàm khởi tạo (__init__) · CC 10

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
