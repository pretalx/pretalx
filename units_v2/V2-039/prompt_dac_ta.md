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
- Mã unit: `V2-039`
- Tên unit: `SpeakerMergeForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/person/interfaces/forms/profile.py`, dòng `250`–`316` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 250 |     def __init__(self, *args, merged, survivor, **kwargs):
 251 |         self.merged = merged
 252 |         self.survivor = survivor
 253 |         self.event = merged.event
 254 |         super().__init__(*args, **kwargs)
 255 |         self.items = []
 256 |         locale_names = dict(self.event.named_locales)
 257 |         for field in MERGE_PROFILE_FIELDS:
 258 |             merged_value = getattr(merged, field) or ""
 259 |             survivor_value = getattr(survivor, field) or ""
 260 |             if field == "locale":
 261 |                 merged_value = locale_names.get(merged_value, merged_value)
 262 |                 survivor_value = locale_names.get(survivor_value, survivor_value)
 263 |             self._add_item(
 264 |                 field,
 265 |                 label=cfp_field_label(
 266 |                     self.event,
 267 |                     field,
 268 |                     default=SpeakerProfile._meta.get_field(field).verbose_name,
 269 |                 ),
 270 |                 kind="markdown" if field == "biography" else "text",
 271 |                 merged_value=merged_value,
 272 |                 survivor_value=survivor_value,
 273 |             )
 274 |         if merged.profile_picture_id or survivor.profile_picture_id:
 275 |             self._add_item(
 276 |                 "picture",
 277 |                 label=_("Profile picture"),
 278 |                 kind="picture",
 279 |                 merged_value=merged.profile_picture,
 280 |                 survivor_value=survivor.profile_picture,
 281 |             )
 282 |         merged_availabilities = list(merged.availabilities.all())
 283 |         survivor_availabilities = list(survivor.availabilities.all())
 284 |         if merged_availabilities or survivor_availabilities:
 285 |             self._add_item(
 286 |                 "availability",
 287 |                 label=_("Availability"),
 288 |                 kind="availability",
 289 |                 merged_value=merged_availabilities,
 290 |                 survivor_value=survivor_availabilities,
 291 |             )
 292 |         questions = active_questions(self.event, target=QuestionTarget.SPEAKER)
 293 |         merged_answers = {
 294 |             answer.question_id: answer
 295 |             for answer in merged.answers.filter(question__in=questions).select_related(
 296 |                 "question"
 297 |             )
 298 |         }
 299 |         survivor_answers = {
 300 |             answer.question_id: answer
 301 |             for answer in survivor.answers.filter(
 302 |                 question__in=questions
 303 |             ).select_related("question")
 304 |         }
 305 |         for question in questions:
 306 |             merged_answer = merged_answers.get(question.pk)
 307 |             survivor_answer = survivor_answers.get(question.pk)
 308 |             if not merged_answer and not survivor_answer:
 309 |                 continue
 310 |             self._add_item(
 311 |                 f"question_{question.pk}",
 312 |                 label=question.question,
 313 |                 kind="text",
 314 |                 merged_value=merged_answer.answer_string if merged_answer else "",
 315 |                 survivor_value=survivor_answer.answer_string if survivor_answer else "",
 316 |             )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, merged, survivor, **kwargs)`
- Đường dẫn import: `pretalx.person.interfaces.forms.profile`
- Thuộc lớp: `SpeakerMergeForm(forms.Form)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, merged, survivor, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._add_item`, `self.event`, `self.items`, `self.merged`, `self.survivor`
- Hàm/phương thức được gọi: `SpeakerProfile._meta.get_field`, `_`, `active_questions`, `cfp_field_label`, `dict`, `getattr`, `list`, `locale_names.get`, `merged.answers.filter`, `merged.answers.filter(question__in=questions).select_related`, `merged.availabilities.all`, `merged_answers.get`, `self._add_item`, `super`, `super().__init__`, `survivor.answers.filter`, `survivor.answers.filter(question__in=questions).select_rela…`, `survivor.availabilities.all`, `survivor_answers.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.cfp.forms import cfp_field_label`
  - `from pretalx.person.domain.profile import MERGE_PROFILE_FIELDS`
  - `from pretalx.person.models import SpeakerProfile`
  - `from pretalx.submission.domain.queries.question import active_questions`
  - `from pretalx.submission.models import QuestionTarget`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.interfaces.forms.profile import SpeakerMergeForm; SpeakerMergeForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): active_questions, cfp_field_label, SpeakerProfile._meta.get_field | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._add_item | gọi trên tham số đầu vào (driver truyền đối tượng giả): merged.availabilities.all, survivor.availabilities.all, merged.answers.filter(question__in=questions).select_related, survivor.answers.filter(question__in=questions).select_rela…, merged.answers.filter, survivor.answers.filter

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

### V2-039 `SpeakerMergeForm.__init__`
`person/interfaces/forms/profile.py:250-316` · hàm khởi tạo (__init__) · CC 7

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
