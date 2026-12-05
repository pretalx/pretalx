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
- Mã unit: `U022`
- Tên unit: `resolve_log_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/log.py`, dòng `193`–`251` · Độ phức tạp (CC): `19`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 193 | def resolve_log_changes(activitylog):
 194 |     if not activitylog.data:
 195 |         return None
 196 |     raw_changes = activitylog.data.get("changes")
 197 |     if not raw_changes:
 198 |         return None
 199 |     obj = activitylog.content_object
 200 |     if not obj:
 201 |         return None
 202 |     result = {}
 203 |     for key, value in raw_changes.items():
 204 |         display = value.copy()
 205 |         if not value.get("old") and not value.get("new"):
 206 |             continue
 207 |         if key.startswith("question-"):
 208 |             question = None
 209 |             if activitylog.event:
 210 |                 question_pk = key.split("-", 1)[-1]
 211 |                 question = activitylog.event.questions.filter(pk=question_pk).first()
 212 |             if question:
 213 |                 display["question"] = question
 214 |                 display["label"] = question.question
 215 |         elif form_field := settings_form_fields().get(type(obj), {}).get(key):
 216 |             display["form_field"] = form_field
 217 |             display["label"] = form_field.label
 218 |             if key in ("locales", "content_locales"):
 219 |                 locale_names = dict(obj.available_content_locales)
 220 |                 display["choices"] = {
 221 |                     code: get_locale_name(code, locale_names) for code in locale_names
 222 |                 }
 223 |         elif "." in key:
 224 |             display["label"] = key.split(".")[-1].replace("_", " ").capitalize()
 225 |         else:
 226 |             try:
 227 |                 field = obj.__class__._meta.get_field(key)
 228 |                 display["field"] = field
 229 |                 if isinstance(field, (ManyToOneRel, ManyToManyRel)):
 230 |                     display["label"] = field.related_model._meta.verbose_name_plural
 231 |                 else:
 232 |                     display["label"] = field.verbose_name
 233 |                 match field:
 234 |                     case ForeignKey():
 235 |                         display["old_display"] = resolve_foreign_key(
 236 |                             field, value.get("old")
 237 |                         )
 238 |                         display["new_display"] = resolve_foreign_key(
 239 |                             field, value.get("new")
 240 |                         )
 241 |                     case ManyToManyField():
 242 |                         display["old_display"] = resolve_many_to_many(
 243 |                             field, value.get("old")
 244 |                         )
 245 |                         display["new_display"] = resolve_many_to_many(
 246 |                             field, value.get("new")
 247 |                         )
 248 |             except FieldDoesNotExist:
 249 |                 display["label"] = EXTRA_CHANGE_LABELS.get(key) or key.capitalize()
 250 |         result[key] = display
 251 |     return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def resolve_log_changes(activitylog)`
- Đường dẫn import: `pretalx.common.log`
- Hàm/phương thức được gọi: `EXTRA_CHANGE_LABELS.get`, `activitylog.data.get`, `activitylog.event.questions.filter`, `activitylog.event.questions.filter(pk=question_pk).first`, `dict`, `get_locale_name`, `isinstance`, `key.capitalize`, `key.split`, `key.split('.')[-1].replace`, `key.split('.')[-1].replace('_', ' ').capitalize`, `key.startswith`, `obj.__class__._meta.get_field`, `raw_changes.items`, `resolve_foreign_key`, `resolve_many_to_many`, `settings_form_fields`, `settings_form_fields().get`, `settings_form_fields().get(type(obj), {}).get`, `type`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.exceptions import FieldDoesNotExist`
  - `from django.db.models import ForeignKey`
  - `from django.db.models import ManyToManyField`
  - `from django.db.models.fields.related import ManyToManyRel`
  - `from django.db.models.fields.related import ManyToOneRel`
  - `from pretalx.common.language import get_locale_name`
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

### U022 `resolve_log_changes`
`common/log.py:193-251` · hàm · CC 19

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
