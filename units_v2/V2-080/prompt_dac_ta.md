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
- Mã unit: `V2-080`
- Tên unit: `EventForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/event/interfaces/forms/event.py`, dòng `191`–`248` · Độ phức tạp (CC): `5`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 191 |     def __init__(self, *args, **kwargs):
 192 |         self.is_administrator = kwargs.pop("is_administrator", False)
 193 |         super().__init__(*args, **kwargs)
 194 |         site_url = f"<code>{settings.SITE_HOST}</code>"
 195 |         self.fields["custom_domain"].help_text += ". " + _(
 196 |             "Make sure to point a CNAME record from your domain to {site_url}."
 197 |         ).format(site_url=site_url)
 198 |         self.initial["locales"] = self.instance.locales
 199 |         self.initial["content_locales"] = self.instance.content_locales
 200 |         self.fields["show_featured"].help_text = (
 201 |             str(self.fields["show_featured"].help_text)
 202 |             + " "
 203 |             + str(_("You can find the page <a {href}>here</a>.")).format(
 204 |                 href=f'href="{self.instance.urls.featured}"'
 205 |             )
 206 |         )
 207 |         if self.instance.get_feature_flag("show_featured") == "never":
 208 |             del self.fields["featured_sessions_text"]
 209 |         if self.instance.custom_domain:
 210 |             self.fields["slug"].widget.addon_before = f"{self.instance.custom_domain}/"
 211 |         if not self.is_administrator:
 212 |             self.fields["slug"].disabled = True
 213 |             self.fields["slug"].help_text = _(
 214 |                 "Please contact your administrator if you need to change the short name of your event."
 215 |             )
 216 |         self.fields["date_to"].help_text = _(
 217 |             "Any sessions you have scheduled already will be moved if you change the event dates. You will have to release a new schedule version to notify all speakers."
 218 |         )
 219 |         self.fields["locales"].choices = [
 220 |             choice
 221 |             for choice in settings.LANGUAGES
 222 |             if settings.LANGUAGES_INFORMATION[choice[0]].get("visible", True)
 223 |             or choice[0] in self.instance.plugin_locales
 224 |         ]
 225 |         self.fields["content_locales"].choices = self.instance.available_content_locales
 226 | 
 227 |         fonts = get_fonts(self.instance)
 228 |         if fonts:
 229 |             default = pgettext_lazy("default choice in a menu", "Default")
 230 |             font_choices = [("", f"Titillium Web ({default})")]
 231 |             font_choices += sorted([(name, name) for name in fonts], key=lambda c: c[0])
 232 |             text_font_choices = [("", f"Muli ({default})")]
 233 |             text_font_choices += sorted(
 234 |                 [(name, name) for name in fonts], key=lambda c: c[0]
 235 |             )
 236 |             self.fields["heading_font"].choices = font_choices
 237 |             self.fields["heading_font"].widget = FontSelect(
 238 |                 fonts=fonts, choices=font_choices, default_font="Titillium Web"
 239 |             )
 240 |             self.fields["text_font"].choices = text_font_choices
 241 |             self.fields["text_font"].widget = FontSelect(
 242 |                 fonts=fonts, choices=text_font_choices, default_font="Muli"
 243 |             )
 244 |         else:
 245 |             del self.fields["heading_font"]
 246 |             del self.fields["text_font"]
 247 | 
 248 |         self._init_attendee_signup_fields()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, **kwargs)`
- Đường dẫn import: `pretalx.event.interfaces.forms.event`
- Thuộc lớp: `EventForm(ReadOnlyFlag, JsonSubfieldMixin, PretalxI18nModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._init_attendee_signup_fields`, `self.fields`, `self.initial`, `self.instance`, `self.is_administrator`
- Hàm/phương thức được gọi: `FontSelect`, `_`, `_('Make sure to point a CNAME record from your domain to {s…`, `get_fonts`, `kwargs.pop`, `pgettext_lazy`, `self._init_attendee_signup_fields`, `self.instance.get_feature_flag`, `settings.LANGUAGES_INFORMATION[choice[0]].get`, `sorted`, `str`, `str(_('You can find the page <a {href}>here</a>.')).format`, `super`, `super().__init__`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from django.utils.translation import gettext_lazy as _`
  - `from django.utils.translation import pgettext_lazy`
  - `from pretalx.common.fonts import get_fonts`
  - `from pretalx.orga.forms.widgets import FontSelect`
- Phụ thuộc môi trường: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.event.interfaces.forms.event import EventForm; EventForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): get_fonts, FontSelect | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._init_attendee_signup_fields, self.instance.get_feature_flag | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.pop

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

### V2-080 `EventForm.__init__`
`event/interfaces/forms/event.py:191-248` · hàm khởi tạo (__init__) · CC 5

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
