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
- Mã unit: `U042`
- Tên unit: `CfPEditorMixin._build_field_data`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/cfp.py`, dòng `975`–`1026` · Độ phức tạp (CC): `16`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 975 |     def _build_field_data(self, key, fields_config, step, form, auto_required):
 976 |         auto_hidden_reason = self.auto_hidden.get(key)
 977 |         is_auto_required = key in auto_required
 978 | 
 979 |         cfp = self.request.event.cfp
 980 |         field_settings = cfp.fields.get(key, default_fields().get(key, {}))
 981 |         visibility = field_settings.get("visibility", "do_not_ask")
 982 | 
 983 |         if is_auto_required:
 984 |             visibility = "required"
 985 |         elif visibility == "do_not_ask" and not auto_hidden_reason:
 986 |             return None
 987 | 
 988 |         custom_config = next((f for f in fields_config if f.get("key") == key), {})
 989 |         custom_label = custom_config.get("label") or ""
 990 |         custom_help_text = custom_config.get("help_text") or ""
 991 | 
 992 |         if isinstance(custom_label, dict):
 993 |             custom_label = LazyI18nString(custom_label)
 994 |         if isinstance(custom_help_text, dict):
 995 |             custom_help_text = LazyI18nString(custom_help_text)
 996 | 
 997 |         label = (
 998 |             custom_label
 999 |             if has_i18n_content(custom_label)
1000 |             else get_field_label(key, step.label_model)
1001 |         )
1002 | 
1003 |         form_field = None
1004 |         if form and key in form.fields:
1005 |             form_field = form[key]
1006 |             if has_i18n_content(custom_label):
1007 |                 form_field.label = custom_label
1008 |             if has_i18n_content(custom_help_text):
1009 |                 form_field.help_text = rich_text(str(custom_help_text))
1010 | 
1011 |         return {
1012 |             "key": key,
1013 |             "label": label,
1014 |             "help_text": custom_help_text,
1015 |             "required": None
1016 |             if visibility == "do_not_ask"
1017 |             else visibility == "required",
1018 |             "min_length": field_settings.get("min_length"),
1019 |             "max_length": field_settings.get("max_length"),
1020 |             "max": field_settings.get("max"),
1021 |             "is_question": False,
1022 |             "form_field": form_field,
1023 |             "default_value": getattr(form, "default_values", {}).get(key),
1024 |             "auto_hidden_reason": auto_hidden_reason,
1025 |             "is_auto_required": is_auto_required,
1026 |         }
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _build_field_data(self, key, fields_config, step, form, auto_required)`
- Đường dẫn import: `pretalx.orga.views.cfp`
- Thuộc lớp: `CfPEditorMixin(object)`
- Thuộc tính `self` được đọc/gán: `self.auto_hidden`, `self.request`
- Hàm/phương thức được gọi: `LazyI18nString`, `cfp.fields.get`, `custom_config.get`, `default_fields`, `default_fields().get`, `f.get`, `field_settings.get`, `get_field_label`, `getattr`, `getattr(form, 'default_values', {}).get`, `has_i18n_content`, `isinstance`, `next`, `rich_text`, `self.auto_hidden.get`, `str`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from i18nfield.strings import LazyI18nString`
  - `from pretalx.common.templatetags.rich_text import rich_text`
  - `from pretalx.submission.models.cfp import default_fields`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U042 `CfPEditorMixin._build_field_data`
`orga/views/cfp.py:975-1026` · phương thức · CC 16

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
