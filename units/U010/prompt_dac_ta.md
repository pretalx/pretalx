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
- Mã unit: `U010`
- Tên unit: `change_row`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/templatetags/history.py`, dòng `64`–`141` · Độ phức tạp (CC): `25`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  63 | @register.inclusion_tag("common/change_row.html", takes_context=True)
  64 | def change_row(context, field, change, log):
  65 |     from pretalx.common.text.diff import preformat_diff, render_diff  # noqa: PLC0415 -- slow import
  66 | 
  67 |     event = context.get("request").event
  68 |     locale = event.locale if event else get_language()
  69 |     question = change.get("question")
  70 |     old_value = change.get("old")
  71 |     new_value = change.get("new")
  72 |     field_obj = change.get("field")
  73 |     form_field = change.get("form_field")
  74 |     label = question.question if question else change.get("label")
  75 |     if not label:
  76 |         label = field
  77 |     if not question:
  78 |         label = capfirst(label)
  79 | 
  80 |     result = {
  81 |         "label": label,
  82 |         "old": old_value,
  83 |         "new": new_value,
  84 |         "question": change.get("question"),
  85 |     }
  86 | 
  87 |     if "old_display" in change or "new_display" in change:
  88 |         result["old"] = change.get("old_display", old_value)
  89 |         result["new"] = change.get("new_display", new_value)
  90 |     elif (field_obj and isinstance(field_obj, models.BooleanField)) or isinstance(
  91 |         form_field, forms.BooleanField
  92 |     ):
  93 |         result["old"] = render_boolean(old_value)
  94 |         result["new"] = render_boolean(new_value)
  95 |     elif choices := (change.get("choices") or form_field_choices(form_field)):
  96 |         result["old"] = resolve_choices(choices, old_value)
  97 |         result["new"] = resolve_choices(choices, new_value)
  98 |     elif isinstance(old_value, (list, tuple)) or isinstance(new_value, (list, tuple)):
  99 |         result["old"] = render_list(old_value)
 100 |         result["new"] = render_list(new_value)
 101 |     elif getattr(log.content_object, f"get_{field}_display", None):
 102 |         result["old"] = get_display(log.content_object, field, old_value)
 103 |         result["new"] = get_display(log.content_object, field, new_value)
 104 |     elif isinstance(old_value, dict) or isinstance(new_value, dict):
 105 |         if not isinstance(old_value, dict):
 106 |             lang = next(iter(new_value)) if len(new_value) == 1 else locale
 107 |             old_value = {lang: old_value or ""}
 108 |         if not isinstance(new_value, dict):
 109 |             lang = next(iter(old_value)) if len(old_value) == 1 else locale
 110 |             new_value = {lang: new_value or ""}
 111 | 
 112 |         languages = set(old_value.keys()) | set(new_value.keys())
 113 |         rows = []
 114 |         for lang in languages:
 115 |             lang_old = old_value.get(lang)
 116 |             lang_new = new_value.get(lang)
 117 |             diff_data = render_diff(lang_old, lang_new)
 118 |             rows.append(
 119 |                 {
 120 |                     "label": None,
 121 |                     "old": lang_old,
 122 |                     "new": lang_new,
 123 |                     "language": lang,
 124 |                     "question": change.get("question"),
 125 |                     "diff_data": diff_data,
 126 |                 }
 127 |             )
 128 |         rows[0]["label"] = label
 129 |         rows[0]["rowspan"] = len(languages)
 130 |         return {"rows": rows, "field": field}
 131 |     else:
 132 |         result["preformatted"] = isinstance(field_obj, models.FileField)
 133 |         result["diff_data"] = render_diff(
 134 |             old_value, new_value, markdown=not result["preformatted"]
 135 |         )
 136 |         if result["preformatted"]:
 137 |             result["diff_data"] = preformat_diff(
 138 |                 result["diff_data"], old_value, new_value
 139 |             )
 140 | 
 141 |     return {"rows": [result], "field": field}
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def change_row(context, field, change, log)`
- Đường dẫn import: `pretalx.common.templatetags.history`
- Decorator: `register.inclusion_tag('common/change_row.html', takes_context=True)`
- Hàm/phương thức được gọi: `capfirst`, `change.get`, `context.get`, `form_field_choices`, `get_display`, `get_language`, `getattr`, `isinstance`, `iter`, `len`, `new_value.get`, `new_value.keys`, `next`, `old_value.get`, `old_value.keys`, `preformat_diff`, `register.inclusion_tag`, `render_boolean`, `render_diff`, `render_list`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django import forms`
  - `from django.db import models`
  - `from django.utils.text import capfirst`
  - `from django.utils.translation import get_language`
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

### U010 `change_row`
`common/templatetags/history.py:64-141` · hàm · CC 25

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
