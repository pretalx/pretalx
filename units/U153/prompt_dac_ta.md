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
- Mã unit: `U153`
- Tên unit: `TemplateColumn.render`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/columns.py`, dòng `174`–`216` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 174 |     def render(self, record, table, value, bound_column, **kwargs):
 175 |         # We can’t call super() here, because there is no way to inject
 176 |         # extra context into TemplateColumn.
 177 |         # So instead we’re adding our own extra context here and then
 178 |         # proceed with the vendored TemplateColumn.render() method
 179 |         context = getattr(table, "context", None) or {}
 180 |         context["table"] = table
 181 |         if not isinstance(context, Context):
 182 |             context = Context(context)
 183 |         for key, context_value in self.template_context.items():
 184 |             if callable(context_value):
 185 |                 context[key] = context_value(record, table)
 186 |             else:
 187 |                 context[key] = context_value
 188 |         context[self.context_object_name] = record
 189 | 
 190 |         additional_context = {
 191 |             "default": bound_column.default,
 192 |             "column": bound_column,
 193 |             "record": record,
 194 |             "value": value,
 195 |             "row_counter": kwargs["bound_row"].row_counter,
 196 |         }
 197 |         additional_context.update(self.extra_context)
 198 |         with context.update(additional_context):
 199 |             # Cells always escape, whatever the surrounding page does.
 200 |             outer_autoescape = context.autoescape
 201 |             context.autoescape = True
 202 |             try:
 203 |                 if self.template_code:
 204 |                     result = Template(self.template_code).render(context)
 205 |                 else:
 206 |                     # Render into the context we already have instead of
 207 |                     # passing request=, which builds a fresh RequestContext
 208 |                     # and runs every context processor once per cell.
 209 |                     result = _cached_template(self.template_name).template.render(
 210 |                         context
 211 |                     )
 212 |             finally:
 213 |                 context.autoescape = outer_autoescape
 214 |             if not result.strip():
 215 |                 return self.placeholder
 216 |             return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def render(self, record, table, value, bound_column, **kwargs)`
- Đường dẫn import: `pretalx.common.tables.columns`
- Thuộc lớp: `TemplateColumn(ExportFlagMixin, tables.TemplateColumn)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, template_context=None, placeholder=None, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.context_object_name`, `self.extra_context`, `self.placeholder`, `self.template_code`, `self.template_context`, `self.template_name`
- Hàm/phương thức được gọi: `Context`, `Template`, `Template(self.template_code).render`, `_cached_template`, `_cached_template(self.template_name).template.render`, `additional_context.update`, `callable`, `context.update`, `context_value`, `getattr`, `isinstance`, `result.strip`, `self.template_context.items`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.template import Context`
  - `from django.template import Template`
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

### U153 `TemplateColumn.render`
`common/tables/columns.py:174-216` · phương thức · CC 7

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
