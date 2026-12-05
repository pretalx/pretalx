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
- Mã unit: `U011`
- Tên unit: `TableExportForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/common/forms/exports.py`, dòng `27`–`105` · Độ phức tạp (CC): `24`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  27 |     def __init__(
  28 |         self,
  29 |         *args,
  30 |         event,
  31 |         user,
  32 |         table_class,
  33 |         table=None,
  34 |         require_name=False,
  35 |         can_save=False,
  36 |         form_id="",
  37 |         **kwargs,
  38 |     ):
  39 |         self.event = event
  40 |         self.user = user
  41 |         self.table_class = table_class
  42 |         super().__init__(*args, **kwargs)
  43 |         if not require_name and can_save:
  44 |             self.fields["save"] = forms.BooleanField(
  45 |                 label=_("Save export"),
  46 |                 required=False,
  47 |                 help_text=_(
  48 |                     "You can re-run a saved export to download current data in the same format."
  49 |                 ),
  50 |             )
  51 |         saving = "save" in self.fields and (
  52 |             self.is_bound
  53 |             and self.fields["save"].widget.value_from_datadict(
  54 |                 self.data, self.files, self.add_prefix("save")
  55 |             )
  56 |         )
  57 |         self.fields["name"].required = require_name or not self.is_bound or saving
  58 |         self.serializers = get_table_serializers(event)
  59 |         self.fields["serializer"] = forms.ChoiceField(
  60 |             label=_("Export format"),
  61 |             choices=[
  62 |                 (identifier, serializer.verbose_name)
  63 |                 for identifier, serializer in self.serializers.items()
  64 |             ],
  65 |             widget=SegmentedRadioSelect,
  66 |             initial=self.instance.serializer or "csv",
  67 |         )
  68 |         posted_serializer = self.fields["serializer"].widget.value_from_datadict(
  69 |             self.data, self.files, self.add_prefix("serializer")
  70 |         )
  71 |         self.option_field_names = []
  72 |         options = self.instance.serializer_options or {}
  73 |         for serializer in self.serializers.values():
  74 |             for name, field in serializer.option_fields(event).items():
  75 |                 saved = options.get(name)
  76 |                 if saved is not None and (
  77 |                     not isinstance(field, forms.ChoiceField) or field.valid_value(saved)
  78 |                 ):
  79 |                     field.initial = saved
  80 |                 if self.is_bound and serializer.identifier != posted_serializer:
  81 |                     field.required = False
  82 |                 field_name = f"{serializer.identifier}_{name}"
  83 |                 self.fields[field_name] = field
  84 |                 self.option_field_names.append((serializer.identifier, field_name))
  85 | 
  86 |         self.live_table = table is not None
  87 |         self.table = table or self._build_table()
  88 |         self.from_list_url = self.is_bound and "filters" in self.data
  89 |         self.fresh_config = not self.is_bound and not self.instance.pk
  90 |         self.filter_data = self._get_filter_data()
  91 |         # The toolbar dialog renders no filter widgets, so an unbound form
  92 |         # for a live table skips building the (query-heavy) filterset.
  93 |         self.filterset = None
  94 |         if table is None or self.is_bound:
  95 |             self.filterset = build_filterset(
  96 |                 table_class, event, user, {}, form_id=form_id
  97 |             )
  98 |         if self.filterset:
  99 |             self.filterset.data = self.filter_data
 100 |             self.filterset.apply_initials = self.from_list_url or self.fresh_config
 101 |         self.columns = self._get_columns()
 102 |         self.ordering = self._get_ordering()
 103 |         self.columns_form = TablePreferencesForm(
 104 |             table=self.table, export=True, selected=self.columns, ordering=self.ordering
 105 |         )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, event, user, table_class, table=None, require_name=False, can_save=False, form_id='', **kwargs)`
- Đường dẫn import: `pretalx.common.forms.exports`
- Thuộc lớp: `TableExportForm(forms.ModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event, user, table_class, table=None, require_name=False, can_save=False, form_id='', **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._build_table`, `self._get_columns`, `self._get_filter_data`, `self._get_ordering`, `self.add_prefix`, `self.columns`, `self.columns_form`, `self.data`, `self.event`, `self.fields`, `self.files`, `self.filter_data`, `self.filterset`, `self.fresh_config`, `self.from_list_url`, `self.instance`, `self.is_bound`, `self.live_table`, `self.option_field_names`, `self.ordering`
- Hàm/phương thức được gọi: `TablePreferencesForm`, `_`, `build_filterset`, `field.valid_value`, `forms.BooleanField`, `forms.ChoiceField`, `get_table_serializers`, `isinstance`, `options.get`, `self._build_table`, `self._get_columns`, `self._get_filter_data`, `self._get_ordering`, `self.add_prefix`, `self.fields['save'].widget.value_from_datadict`, `self.fields['serializer'].widget.value_from_datadict`, `self.option_field_names.append`, `self.serializers.items`, `self.serializers.values`, `serializer.option_fields`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django import forms`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.forms.tables import TablePreferencesForm`
  - `from pretalx.common.forms.widgets import SegmentedRadioSelect`
  - `from pretalx.common.tables.export import build_filterset`
  - `from pretalx.common.tables.export import get_table_serializers`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)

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

### U011 `TableExportForm.__init__`
`common/forms/exports.py:27-105` · hàm khởi tạo (__init__) · CC 24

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
