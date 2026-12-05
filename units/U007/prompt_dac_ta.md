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
- Mã unit: `U007`
- Tên unit: `form_media`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/templatetags/form_media.py`, dòng `33`–`93` · Độ phức tạp (CC): `26`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  32 | @register.simple_tag(takes_context=True)
  33 | def form_media(
  34 |     context, always_base=False, extra_js=None, extra_css=None, table_media=False
  35 | ):
  36 |     # The entire point of this tag is to make sure that all form media is merged
  37 |     # and then only added once per template. If this tag has been invoked before,
  38 |     # it’s a noop.
  39 |     singleton_key = "__form_media_only_once"
  40 |     flat_context = context.flatten()
  41 |     if flat_context.get(singleton_key):
  42 |         return ""
  43 |     context[singleton_key] = True
  44 | 
  45 |     media = forms.Media()
  46 |     for name, item in context.flatten().items():
  47 |         if isinstance(item, forms.BaseFormSet):
  48 |             # with suppress(StopIteration):
  49 |             try:
  50 |                 first_form = next(iter(item))
  51 |                 media += first_form.media
  52 |             except StopIteration:
  53 |                 with suppress(Exception):
  54 |                     media += item.empty_form.media
  55 |             media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media
  56 |         elif isinstance(item, forms.BaseForm):
  57 |             media += item.media
  58 |         elif isinstance(item, forms.Media):
  59 |             media += item
  60 |         elif isinstance(item, (list, set)) and item:
  61 |             first_item = next(iter(item))
  62 |             if first_item and isinstance(first_item, forms.BaseForm):
  63 |                 if name == "extra_forms":
  64 |                     # This is the only current case of inherently different forms
  65 |                     # provided in a list, as these are the result of plugin hooks.
  66 |                     for subitem in item:
  67 |                         if isinstance(subitem, forms.BaseForm):
  68 |                             media += subitem.media
  69 |                 else:
  70 |                     # For all other form lists, let's assume that they are formset-like,
  71 |                     # and all require the same media files.
  72 |                     media += first_item.media
  73 |     if always_base or media._js or media._css:  # noqa: SLF001 -- Django Media internal
  74 |         media = DEFAULT_FORM_MEDIA + media
  75 |     if table_media:
  76 |         table = context.get("table")
  77 |         # Table-less filter bars (history, bulk review, mail compose) put the
  78 |         # filterset into the context directly.
  79 |         if context.get("filterset") or getattr(table, "filterset", None):
  80 |             media += FILTER_MEDIA
  81 |         if table:
  82 |             media += DEFAULT_TABLE_MEDIA
  83 |             if getattr(table, "configuration_form", None):
  84 |                 media += table.configuration_form.media
  85 |             if getattr(table, "exportable", False):
  86 |                 media += table.export_form.media + table.export_form.columns_form.media
  87 |     if extra_js:
  88 |         media += forms.Media(
  89 |             js=[forms.Script(js, defer="") for js in extra_js.split(",")]
  90 |         )
  91 |     if extra_css:
  92 |         media += forms.Media(css={"all": extra_css.split(",")})
  93 |     return media
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def form_media(context, always_base=False, extra_js=None, extra_css=None, table_media=False)`
- Đường dẫn import: `pretalx.common.templatetags.form_media`
- Decorator: `register.simple_tag(takes_context=True)`
- Hàm/phương thức được gọi: `context.flatten`, `context.flatten().items`, `context.get`, `extra_css.split`, `extra_js.split`, `flat_context.get`, `forms.Media`, `forms.Script`, `getattr`, `isinstance`, `iter`, `next`, `register.simple_tag`, `suppress`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from contextlib import suppress`
  - `from django import forms`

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

### U007 `form_media`
`common/templatetags/form_media.py:33-93` · hàm · CC 26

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
