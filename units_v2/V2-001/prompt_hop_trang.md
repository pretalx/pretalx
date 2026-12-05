# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `V2-001`
- Tên unit: `copy_event_data`
- Loại: `hàm`
- Vị trí: `src/pretalx/event/domain/event.py`, dòng `154`–`336`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 20 (Tổng nhánh C2: 40; N = 54, E = 73, V(G) = 21)

START → 1
1   L160–178: delta = event.date_from - source.date_from … if skip_attributes:   đúng → 2   sai → 3
2   L179: clonable_attributes = [   → 3
3   L182: for attribute in clonable_attributes:   lặp → 4   thoát vòng lặp → 5
4   L183: setattr(event, attribute, getattr(source, attribute))   → 3
5   L184: event.save()   → 6
6   L186: for extra_link in source.extra_links.all():   lặp → 7   thoát vòng lặp → 8
7   L187–189: extra_link.pk = None … extra_link.save()   → 6
8   L191: event.mail_templates.all().delete()   → 9
9   L192: for mail_template in source.mail_templates.filter(is_auto_created=False):   lặp → 10   thoát vòng lặp → 11
10  L193–195: mail_template.pk = None … mail_template.save()   → 9
11  L200–201: event.submission_types.exclude(pk=event.cfp.… … submission_type_map = {}   → 12
12  L202: for submission_type in source.submission_types.all():   lặp → 13   thoát vòng lặp → 15
13  L203–209: old_pk = submission_type.pk … if is_default:   sai → 12   đúng → 14
14  L210–213: old_default = event.cfp.default_type … old_default.delete(skip_log=True)   → 12
15  L215: track_map = {}   → 16
16  L216: for track in source.tracks.all():   lặp → 17   thoát vòng lặp → 18
17  L217–221: old_pk = track.pk … track_map[old_pk] = track   → 16
18  L223: for team in teams:   lặp → 19   thoát vòng lặp → 20
19  L224–226: team.limit_events.add(event) … team.limit_tracks.add(*(track_map[pk] for pk…   → 18
20  L228: tag_map = {}   → 21
21  L229: for tag in source.tags.all():   lặp → 22   thoát vòng lặp → 23
22  L230–234: old_pk = tag.pk … tag_map[old_pk] = tag   → 21
23  L236: if not event.rooms.exists():   đúng → 24   sai → 28
24  L239: for room in source.rooms.visible():   lặp → 25   thoát vòng lặp → 28
25  L240–243: availabilities = list(room.availabilities.al… … room.save()   → 26
26  L244: for availability in availabilities:   thoát vòng lặp → 24   lặp → 27
27  L245–250: availability.pk = None … availability.save()   → 26
28  L253: question_map = {}   → 29
29  L254: for question in source.questions.all():   lặp → 30   thoát vòng lặp → 34
30  L255–263: old_pk = question.pk … question.submission_types.set([submission_ty…   → 31
31  L264: for option in options:   lặp → 32   thoát vòng lặp → 33
32  L265–267: option.pk = None … option.save()   → 31
33  L268: question_map[old_pk] = question   → 29
34  L270: information_map = {}   → 35
35  L271: for information in source.information.all():   lặp → 36   thoát vòng lặp → 37
36  L272–280: old_pk = information.pk … information_map[old_pk] = information   → 35
37  L282: event.review_phases.all().delete()   → 38
38  L285: for review_phase in source.review_phases.all():   lặp → 39   thoát vòng lặp → 44
39  L286–289: review_phase.pk = None … if review_phase.start:   đúng → 40   sai → 41
40  L290: review_phase.start += delta   → 41
41  L291: if review_phase.end:   đúng → 42   sai → 43
42  L292: review_phase.end += delta   → 43
43  L293: review_phase.save()   → 38
44  L295–297: event.score_categories.all().delete() … score_category_map = {}   → 45
45  L298–305: for score_category in source.score_categorie… … score_category.limit_tracks.set([track_map[p…   → 46
46  L306: for score in scores:   lặp → 47   thoát vòng lặp → 48
47  L307–309: score.pk = None … score.save()   → 46
48  L310: score_category_map[old_pk] = score_category   → 45
49  L318: event.settings.flush()   → 50
50  L320: for user_prefs in source.user_preferences.all():   lặp → 51   thoát vòng lặp → 52
51  L321–323: user_prefs.pk = None … user_prefs.save()   → 50
52  L325–336: event.cfp.copy_data_from(source.cfp, skip_at… … initialise_event(event)   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L178→L179 (Đúng)
  2. L178→L182 (Sai)
  3. L182→L183 (lặp)
  4. L182→L184 (thoát vòng lặp)
  5. L186→L187 (lặp)
  6. L186→L191 (thoát vòng lặp)
  7. L192→L193 (lặp)
  8. L192→L200 (thoát vòng lặp)
  9. L202→L203 (lặp)
  10. L202→L215 (thoát vòng lặp)
  11. L209→L202 (Sai)
  12. L209→L210 (Đúng)
  13. L216→L217 (lặp)
  14. L216→L223 (thoát vòng lặp)
  15. L223→L224 (lặp)
  16. L223→L228 (thoát vòng lặp)
  17. L229→L230 (lặp)
  18. L229→L236 (thoát vòng lặp)
  19. L236→L239 (Đúng)
  20. L236→L253 (Sai)
  21. L239→L240 (lặp)
  22. L239→L253 (thoát vòng lặp)
  23. L244→L239 (thoát vòng lặp)
  24. L244→L245 (lặp)
  25. L254→L255 (lặp)
  26. L254→L270 (thoát vòng lặp)
  27. L264→L265 (lặp)
  28. L264→L268 (thoát vòng lặp)
  29. L271→L272 (lặp)
  30. L271→L282 (thoát vòng lặp)
  31. L285→L286 (lặp)
  32. L285→L295 (thoát vòng lặp)
  33. L289→L290 (Đúng)
  34. L289→L291 (Sai)
  35. L291→L292 (Đúng)
  36. L291→L293 (Sai)
  37. L306→L307 (lặp)
  38. L306→L310 (thoát vòng lặp)
  39. L320→L321 (lặp)
  40. L320→L325 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_001_copy_event_data.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.event.domain.event`
- Chữ ký gọi: `def copy_event_data(event, source, skip_attributes=None, teams=())`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.domain.event import copy_event_data; copy_event_data(...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): event_copy_data.send | hàm/lớp/biến cùng module (thay bằng stub): initialise_event | gọi trên tham số đầu vào (driver truyền đối tượng giả): event.save, source.extra_links.all, event.mail_templates.all().delete, source.mail_templates.filter, event.submission_types.exclude(pk=event.cfp.default_type_id…, source.submission_types.all, … (+19)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `V2-001-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_001_copy_event_data.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
