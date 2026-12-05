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
- Mã unit: `V2-002`
- Tên unit: `SubmissionOrgaForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/submission/interfaces/forms/submission.py`, dòng `320`–`417` · Độ phức tạp (CC): `18`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 320 |     def __init__(self, event, anonymise=False, **kwargs):
 321 |         self.event = event
 322 |         initial_slot = {}
 323 |         instance = kwargs.get("instance")
 324 |         if instance and not instance._state.adding:
 325 |             slot = (
 326 |                 instance.slots.filter(schedule__version__isnull=True)
 327 |                 .select_related("room")
 328 |                 .filter(start__isnull=False)
 329 |                 .order_by("start")
 330 |                 .first()
 331 |             )
 332 |             if slot:
 333 |                 initial_slot = {
 334 |                     "room": slot.room,
 335 |                     "start": slot.local_start,
 336 |                     "end": slot.local_end,
 337 |                 }
 338 |         if anonymise:
 339 |             kwargs.pop("initial", None)
 340 |             initial = {}
 341 |             instance = kwargs.pop("instance", None)
 342 |             previous_data = instance.anonymised or {}
 343 |             for key in self._meta.fields:
 344 |                 initial[key] = (
 345 |                     previous_data.get(key) or getattr(instance, key, None) or ""
 346 |                 )
 347 |                 if hasattr(initial[key], "all"):  # Tags, for the moment
 348 |                     initial[key] = initial[key].all()
 349 |             kwargs["initial"] = initial
 350 |         kwargs["initial"] = kwargs.get("initial") or {}
 351 |         kwargs["initial"].update(initial_slot)
 352 |         super().__init__(**kwargs)
 353 |         if "submission_type" in self.fields:
 354 |             self.fields["submission_type"].queryset = self.event.submission_types.all()
 355 |         if not self.event.tags.exists():
 356 |             self.fields.pop("tags", None)
 357 |         elif "tags" in self.fields:
 358 |             self.fields["tags"].queryset = self.event.tags.all()
 359 |             self.fields["tags"].required = False
 360 | 
 361 |         if self.instance._state.adding and not anonymise:
 362 |             state_field = self.fields["state"]
 363 |             state_field.choices = [
 364 |                 choice
 365 |                 for choice in state_field.choices
 366 |                 if choice[0] != SubmissionStates.DRAFT
 367 |             ]
 368 |             state_field.initial = SubmissionStates.SUBMITTED
 369 |         else:
 370 |             self.fields.pop("state", None)
 371 |         if (
 372 |             self.instance._state.adding
 373 |             or self.instance.state in SubmissionStates.accepted_states
 374 |         ):
 375 |             self.fields["room"] = forms.ModelChoiceField(
 376 |                 required=False,
 377 |                 queryset=event.rooms.visible(),
 378 |                 label=TalkSlot._meta.get_field("room").verbose_name,
 379 |                 initial=initial_slot.get("room"),
 380 |                 widget=EnhancedSelect,
 381 |             )
 382 |             self.fields["start"] = DateTimeField(
 383 |                 required=False,
 384 |                 label=TalkSlot._meta.get_field("start").verbose_name,
 385 |                 widget=HtmlDateTimeInput,
 386 |                 initial=initial_slot.get("start"),
 387 |             )
 388 |             self.fields["end"] = DateTimeField(
 389 |                 required=False,
 390 |                 label=TalkSlot._meta.get_field("end").verbose_name,
 391 |                 widget=HtmlDateTimeInput,
 392 |                 initial=initial_slot.get("end"),
 393 |             )
 394 |         if "abstract" in self.fields:
 395 |             self.fields["abstract"].widget.attrs["rows"] = 2
 396 |         if not event.get_feature_flag("present_multiple_times"):
 397 |             self.fields.pop("slot_count", None)
 398 |         if not event.has_active_tracks:
 399 |             self.fields.pop("track", None)
 400 |         elif "track" in self.fields:
 401 |             self.fields["track"].queryset = event.tracks.all()
 402 |         if "content_locale" in self.fields:
 403 |             if len(event.content_locales) == 1:
 404 |                 self.fields.pop("content_locale")
 405 |             else:
 406 |                 self.fields["content_locale"].choices = self.event.named_content_locales
 407 |         # If duration is not required, point out that the default is the session type's duration,
 408 |         # but only if there is more than one session type, because otherwise users will be
 409 |         # confused what that is.
 410 |         if (
 411 |             "duration" in self.fields
 412 |             and not self.fields["duration"].required
 413 |             and "submission_type" in self.fields
 414 |             and len(self.fields["submission_type"].queryset) > 1
 415 |         ):
 416 |             self.fields["duration"].help_text += " " + str(phrases.base.duration_help)
 417 |         self._configure_attendee_signup_required()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, event, anonymise=False, **kwargs)`
- Đường dẫn import: `pretalx.submission.interfaces.forms.submission`
- Thuộc lớp: `SubmissionOrgaForm(ReadOnlyFlag, RequestRequire, forms.ModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, event, anonymise=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._configure_attendee_signup_required`, `self._meta`, `self.event`, `self.fields`, `self.instance`
- Hàm/phương thức được gọi: `DateTimeField`, `TalkSlot._meta.get_field`, `event.get_feature_flag`, `event.rooms.visible`, `event.tracks.all`, `forms.ModelChoiceField`, `getattr`, `hasattr`, `initial[key].all`, `initial_slot.get`, `instance.slots.filter`, `instance.slots.filter(schedule__version__isnull=True).selec…`, `kwargs.get`, `kwargs.pop`, `kwargs['initial'].update`, `len`, `previous_data.get`, `self._configure_attendee_signup_required`, `self.event.submission_types.all`, `self.event.tags.all`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django import forms`
  - `from pretalx.common.forms.fields import DateTimeField`
  - `from pretalx.common.forms.widgets import EnhancedSelect`
  - `from pretalx.common.forms.widgets import HtmlDateTimeInput`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.schedule.models import TalkSlot`
  - `from pretalx.submission.models import SubmissionStates`
- Phụ thuộc môi trường: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm; SubmissionOrgaForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): DateTimeField, TalkSlot._meta.get_field | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._configure_attendee_signup_required, self.event.submission_types.all, self.event.tags.exists, self.fields.pop, self.event.tags.all | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get, kwargs['initial'].update, kwargs.pop, event.get_feature_flag, event.tracks.all, event.rooms.visible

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

### V2-002 `SubmissionOrgaForm.__init__`
`submission/interfaces/forms/submission.py:320-417` · hàm khởi tạo (__init__) · CC 18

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
