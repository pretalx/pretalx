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
- Mã unit: `V2-001`
- Tên unit: `copy_event_data`
- Loại: `hàm`
- Vị trí: `src/pretalx/event/domain/event.py`, dòng `154`–`336` · Độ phức tạp (CC): `21`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 153 | @scopes_disabled()
 154 | def copy_event_data(event, source, skip_attributes=None, teams=()):
 155 |     """Copy configuration from ``source`` onto ``event`` in place.
 156 | 
 157 |     Dates are shifted based on the ``date_from`` delta. Triggers
 158 |     ``initialise_event`` to make sure the resulting event is complete.
 159 |     """
 160 |     delta = event.date_from - source.date_from
 161 | 
 162 |     clonable_attributes = [
 163 |         "locale",
 164 |         "locales",
 165 |         "primary_color",
 166 |         "timezone",
 167 |         "email",
 168 |         "plugins",
 169 |         "feature_flags",
 170 |         "display_settings",
 171 |         "review_settings",
 172 |         "mail_settings",
 173 |         "attendee_signup_settings",
 174 |         "content_locales",
 175 |         "landing_page_text",
 176 |         "featured_sessions_text",
 177 |     ]
 178 |     if skip_attributes:
 179 |         clonable_attributes = [
 180 |             attr for attr in clonable_attributes if attr not in skip_attributes
 181 |         ]
 182 |     for attribute in clonable_attributes:
 183 |         setattr(event, attribute, getattr(source, attribute))
 184 |     event.save()
 185 | 
 186 |     for extra_link in source.extra_links.all():
 187 |         extra_link.pk = None
 188 |         extra_link.event = event
 189 |         extra_link.save()
 190 | 
 191 |     event.mail_templates.all().delete()
 192 |     for mail_template in source.mail_templates.filter(is_auto_created=False):
 193 |         mail_template.pk = None
 194 |         mail_template.event = event
 195 |         mail_template.save()
 196 | 
 197 |     # Submission types need a bespoke loop: the target's CfP already
 198 |     # points at a freshly-created default type, which we have to swap
 199 |     # for the source's default before deleting the placeholder.
 200 |     event.submission_types.exclude(pk=event.cfp.default_type_id).delete()
 201 |     submission_type_map = {}
 202 |     for submission_type in source.submission_types.all():
 203 |         old_pk = submission_type.pk
 204 |         is_default = submission_type == source.cfp.default_type
 205 |         submission_type.pk = None
 206 |         submission_type.event = event
 207 |         submission_type.save()
 208 |         submission_type_map[old_pk] = submission_type
 209 |         if is_default:
 210 |             old_default = event.cfp.default_type
 211 |             event.cfp.default_type = submission_type
 212 |             event.cfp.save()
 213 |             old_default.delete(skip_log=True)
 214 | 
 215 |     track_map = {}
 216 |     for track in source.tracks.all():
 217 |         old_pk = track.pk
 218 |         track.pk = None
 219 |         track.event = event
 220 |         track.save()
 221 |         track_map[old_pk] = track
 222 | 
 223 |     for team in teams:
 224 |         team.limit_events.add(event)
 225 |         track_pks = team.limit_tracks.values_list("pk", flat=True)
 226 |         team.limit_tracks.add(*(track_map[pk] for pk in track_pks if pk in track_map))
 227 | 
 228 |     tag_map = {}
 229 |     for tag in source.tags.all():
 230 |         old_pk = tag.pk
 231 |         tag.pk = None
 232 |         tag.event = event
 233 |         tag.save()
 234 |         tag_map[old_pk] = tag
 235 | 
 236 |     if not event.rooms.exists():
 237 |         # Rooms own availabilities (FK), and we shift each availability
 238 |         # by the date delta — bespoke loop.
 239 |         for room in source.rooms.visible():
 240 |             availabilities = list(room.availabilities.all())
 241 |             room.pk = None
 242 |             room.event = event
 243 |             room.save()
 244 |             for availability in availabilities:
 245 |                 availability.pk = None
 246 |                 availability.room = room
 247 |                 availability.event = event
 248 |                 availability.start += delta
 249 |                 availability.end += delta
 250 |                 availability.save()
 251 | 
 252 |     # Questions own options (FK) and have two m2m to remapped collections.
 253 |     question_map = {}
 254 |     for question in source.questions.all():
 255 |         old_pk = question.pk
 256 |         options = list(question.options.all())
 257 |         track_pks = list(question.tracks.values_list("pk", flat=True))
 258 |         type_pks = list(question.submission_types.values_list("pk", flat=True))
 259 |         question.pk = None
 260 |         question.event = event
 261 |         question.save()
 262 |         question.tracks.set([track_map[pk] for pk in track_pks])
 263 |         question.submission_types.set([submission_type_map[pk] for pk in type_pks])
 264 |         for option in options:
 265 |             option.pk = None
 266 |             option.question = question
 267 |             option.save()
 268 |         question_map[old_pk] = question
 269 | 
 270 |     information_map = {}
 271 |     for information in source.information.all():
 272 |         old_pk = information.pk
 273 |         track_pks = list(information.limit_tracks.values_list("pk", flat=True))
 274 |         type_pks = list(information.limit_types.values_list("pk", flat=True))
 275 |         information.pk = None
 276 |         information.event = event
 277 |         information.save()
 278 |         information.limit_tracks.set([track_map[pk] for pk in track_pks])
 279 |         information.limit_types.set([submission_type_map[pk] for pk in type_pks])
 280 |         information_map[old_pk] = information
 281 | 
 282 |     event.review_phases.all().delete()
 283 | 
 284 |     # Review phases are date-shifted and force-deactivated.
 285 |     for review_phase in source.review_phases.all():
 286 |         review_phase.pk = None
 287 |         review_phase.event = event
 288 |         review_phase.is_active = False
 289 |         if review_phase.start:
 290 |             review_phase.start += delta
 291 |         if review_phase.end:
 292 |             review_phase.end += delta
 293 |         review_phase.save()
 294 | 
 295 |     event.score_categories.all().delete()
 296 |     # Score categories own scores (FK) and have a tracks m2m.
 297 |     score_category_map = {}
 298 |     for score_category in source.score_categories.all():
 299 |         old_pk = score_category.pk
 300 |         scores = list(score_category.scores.all())
 301 |         track_pks = list(score_category.limit_tracks.values_list("pk", flat=True))
 302 |         score_category.pk = None
 303 |         score_category.event = event
 304 |         score_category.save()
 305 |         score_category.limit_tracks.set([track_map[pk] for pk in track_pks])
 306 |         for score in scores:
 307 |             score.pk = None
 308 |             score.category = score_category
 309 |             score.save()
 310 |         score_category_map[old_pk] = score_category
 311 | 
 312 |     for sett in source.settings._objects.all():  # noqa: SLF001 -- hierarkey internal
 313 |         if sett.value.startswith("file://"):
 314 |             continue
 315 |         sett.object = event
 316 |         sett.pk = None
 317 |         sett.save()
 318 |     event.settings.flush()
 319 | 
 320 |     for user_prefs in source.user_preferences.all():
 321 |         user_prefs.pk = None
 322 |         user_prefs.event = event
 323 |         user_prefs.save()
 324 | 
 325 |     event.cfp.copy_data_from(source.cfp, skip_attributes=skip_attributes)
 326 |     event_copy_data.send(
 327 |         sender=event,
 328 |         other=source.slug,
 329 |         question_map=question_map,
 330 |         track_map=track_map,
 331 |         submission_type_map=submission_type_map,
 332 |         tag_map=tag_map,
 333 |         score_category_map=score_category_map,
 334 |         speaker_information_map=information_map,
 335 |     )
 336 |     initialise_event(event)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def copy_event_data(event, source, skip_attributes=None, teams=())`
- Đường dẫn import: `pretalx.event.domain.event`
- Decorator: `scopes_disabled()`
- Hàm/phương thức được gọi: `availability.save`, `event.cfp.copy_data_from`, `event.cfp.save`, `event.mail_templates.all`, `event.mail_templates.all().delete`, `event.review_phases.all`, `event.review_phases.all().delete`, `event.rooms.exists`, `event.save`, `event.score_categories.all`, `event.score_categories.all().delete`, `event.settings.flush`, `event.submission_types.exclude`, `event.submission_types.exclude(pk=event.cfp.default_type_id…`, `event_copy_data.send`, `extra_link.save`, `getattr`, `information.limit_tracks.set`, `information.limit_tracks.values_list`, `information.limit_types.set`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django_scopes import scopes_disabled`
  - `from pretalx.orga.signals import event_copy_data`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.domain.event import copy_event_data; copy_event_data(...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): event_copy_data.send | hàm/lớp/biến cùng module (thay bằng stub): initialise_event | gọi trên tham số đầu vào (driver truyền đối tượng giả): event.save, source.extra_links.all, event.mail_templates.all().delete, source.mail_templates.filter, event.submission_types.exclude(pk=event.cfp.default_type_id…, source.submission_types.all, … (+19)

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

### V2-001 `copy_event_data`
`event/domain/event.py:154-336` · hàm · CC 21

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
