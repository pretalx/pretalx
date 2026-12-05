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
- Mã unit: `V2-003`
- Tên unit: `SpeakerProfileForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/person/interfaces/forms/profile.py`, dòng `31`–`150` · Độ phức tạp (CC): `16`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  31 |     def __init__(
  32 |         self,
  33 |         *args,
  34 |         event,
  35 |         name=None,
  36 |         with_email=True,
  37 |         essential_only=False,
  38 |         is_orga=False,
  39 |         **kwargs,
  40 |     ):
  41 |         self.event = event
  42 |         self.essential_only = essential_only
  43 |         self.is_orga = is_orga
  44 |         instance = kwargs.get("instance")
  45 |         self.user = instance.user if instance else None
  46 |         self._show_email = with_email and instance is not None and not essential_only
  47 |         self._show_locale = (
  48 |             is_orga
  49 |             and not essential_only
  50 |             and instance is not None
  51 |             and len(event.named_locales) > 1
  52 |         )
  53 | 
  54 |         super().__init__(*args, **kwargs)
  55 | 
  56 |         if self.event and "availabilities" in self.fields:
  57 |             self.fields["availabilities"].event = self.event
  58 |             self.fields["availabilities"].instance = self.instance
  59 |             self.fields["availabilities"].set_initial_from_instance()
  60 |             self.initial["availabilities"] = self.fields["availabilities"].initial
  61 | 
  62 |         if self.instance and self.instance.name:
  63 |             name_initial = self.instance.name
  64 |         else:
  65 |             name_initial = name or (self.user.name if self.user else None)
  66 |         name_field = User._meta.get_field("name")
  67 |         self.fields["name"] = name_field.formfield(
  68 |             initial=name_initial,
  69 |             disabled=self.read_only,
  70 |             help_text=name_field.help_text,
  71 |         )
  72 |         self._update_cfp_texts("name")
  73 | 
  74 |         if self._show_email:
  75 |             email_field = self.fields["email"]
  76 |             account_email = self.user.email if self.user else None
  77 |             if account_email:
  78 |                 email_field.widget.attrs.setdefault("placeholder", account_email)
  79 |                 if not email_field.help_text:
  80 |                     email_field.help_text = _(
  81 |                         "Leave empty to use the account email address ({email})."
  82 |                     ).format(email=account_email)
  83 |         else:
  84 |             self.fields.pop("email", None)
  85 | 
  86 |         if self._show_locale:
  87 |             locale_field = self.fields["locale"]
  88 |             locale_names = dict(self.event.named_locales)
  89 |             fallback = self.user.locale if self.user else None
  90 |             if fallback not in self.event.locales:
  91 |                 fallback = self.event.locale
  92 |             locale_field.choices = [
  93 |                 (
  94 |                     "",
  95 |                     _("Automatic ({locale})").format(
  96 |                         locale=locale_names.get(fallback, fallback)
  97 |                     ),
  98 |                 ),
  99 |                 *self.event.named_locales,
 100 |             ]
 101 |         else:
 102 |             self.fields.pop("locale", None)
 103 | 
 104 |         if "avatar" in self.fields:
 105 |             current_picture = (
 106 |                 self.instance.profile_picture
 107 |                 if self.instance and not self.instance._state.adding
 108 |                 else None
 109 |             )
 110 |             self.fields["avatar"].user = self.user
 111 |             self.fields["avatar"].current_picture = current_picture
 112 |             self.fields["avatar"].upload_only = self.is_orga
 113 |             self.fields["avatar"].set_widget_data()
 114 | 
 115 |         if self.field_configuration:
 116 |             field_order = [
 117 |                 field_data["key"] for field_data in self.field_configuration.values()
 118 |             ]
 119 |             self._reorder_fields(field_order)
 120 |         else:
 121 |             for field_name, field in self.fields.items():
 122 |                 if label := cfp_field_label(self.event, field_name):
 123 |                     field.label = label
 124 | 
 125 |         if (
 126 |             "biography" in self.fields
 127 |             and self.user
 128 |             and not self.is_orga
 129 |             and not self.read_only
 130 |             and not getattr(self.instance, "biography", None)
 131 |         ):
 132 |             suggestions = list(
 133 |                 other_speaker_profiles(self.instance)
 134 |                 .filter(biography__gt="")
 135 |                 .values_list("pk", "event__name", "biography")
 136 |             )
 137 |             if suggestions:
 138 |                 self.fields["biography"].widget = BiographyWidget(
 139 |                     suggestions=[
 140 |                         {"id": pk, "event_name": event_name, "biography": bio}
 141 |                         for pk, event_name, bio in suggestions
 142 |                     ]
 143 |                 )
 144 | 
 145 |         if not self.is_orga:
 146 |             self.fields.pop("internal_notes", None)
 147 | 
 148 |         if self.is_bound and not self.is_valid() and "availabilities" in self.errors:
 149 |             self.data = self.data.copy()
 150 |             self.data["availabilities"] = self.initial["availabilities"]
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, event, name=None, with_email=True, essential_only=False, is_orga=False, **kwargs)`
- Đường dẫn import: `pretalx.person.interfaces.forms.profile`
- Thuộc lớp: `SpeakerProfileForm(CfPFormMixin, ReadOnlyFlag, RequestRequire, forms.ModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event, name=None, with_email=True, essential_only=False, is_orga=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._reorder_fields`, `self._show_email`, `self._show_locale`, `self._update_cfp_texts`, `self.data`, `self.errors`, `self.essential_only`, `self.event`, `self.field_configuration`, `self.fields`, `self.initial`, `self.instance`, `self.is_bound`, `self.is_orga`, `self.is_valid`, `self.read_only`, `self.user`
- Hàm/phương thức được gọi: `BiographyWidget`, `User._meta.get_field`, `_`, `_('Automatic ({locale})').format`, `_('Leave empty to use the account email address ({email}).'…`, `cfp_field_label`, `dict`, `email_field.widget.attrs.setdefault`, `getattr`, `kwargs.get`, `len`, `list`, `locale_names.get`, `name_field.formfield`, `other_speaker_profiles`, `other_speaker_profiles(self.instance).filter`, `other_speaker_profiles(self.instance).filter(biography__gt=…`, `self._reorder_fields`, `self._update_cfp_texts`, `self.data.copy`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.cfp.forms import cfp_field_label`
  - `from pretalx.person.domain.queries.profile import other_speaker_profiles`
  - `from pretalx.person.interfaces.forms.widgets import BiographyWidget`
  - `from pretalx.person.models import User`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.interfaces.forms.profile import SpeakerProfileForm; SpeakerProfileForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `7` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): User._meta.get_field, other_speaker_profiles(self.instance).filter(biography__gt=…, BiographyWidget, cfp_field_label, other_speaker_profiles(self.instance).filter, other_speaker_profiles | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._update_cfp_texts, self.fields['availabilities'].set_initial_from_instance, self.fields.pop, self.fields['avatar'].set_widget_data, self._reorder_fields, self.fields.items, … (+3) | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get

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

### V2-003 `SpeakerProfileForm.__init__`
`person/interfaces/forms/profile.py:31-150` · hàm khởi tạo (__init__) · CC 16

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
