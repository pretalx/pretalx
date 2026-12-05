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
- Mã unit: `V2-036`
- Tên unit: `EventDashboardView.get_context_data`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/dashboard.py`, dòng `314`–`466` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 314 |     def get_context_data(self, **kwargs):
 315 |         # Tiles can have priorities
 316 |         # Priorities are meant to be between 0 and 100
 317 |         # 0 is the first tile, the go-live tile
 318 |         # 100+ is whatever can go to the very end
 319 |         # actions should be between 10 and 30
 320 |         # general stats start at 50
 321 |         result = super().get_context_data(**kwargs)
 322 |         event = self.request.event
 323 |         _now = now()
 324 |         today = _now.date()
 325 |         can_change_settings = self.request.user.has_perm("event.update_event", event)
 326 |         can_change_submissions = self.request.user.has_perm(
 327 |             "submission.orga_update_submission", event
 328 |         )
 329 |         result["tiles"] = self.get_cfp_tiles(
 330 |             _now, can_change_submissions=can_change_submissions
 331 |         )
 332 |         if today < event.date_from:
 333 |             days = (event.date_from - today).days
 334 |             result["tiles"].append(
 335 |                 {
 336 |                     "large": days,
 337 |                     "small": ngettext_lazy(
 338 |                         "day until event start", "days until event start", days
 339 |                     ),
 340 |                     "priority": 10,
 341 |                 }
 342 |             )
 343 |         elif today > event.date_to:
 344 |             days = (today - event.date_to).days
 345 |             result["tiles"].append(
 346 |                 {
 347 |                     "large": days,
 348 |                     "small": ngettext_lazy(
 349 |                         "day since event end", "days since event end", days
 350 |                     ),
 351 |                     "priority": 80,
 352 |                 }
 353 |             )
 354 |         elif event.date_to != event.date_from:
 355 |             result["running_day"] = (today - event.date_from).days + 1
 356 |             result["running_day_total"] = (event.date_to - event.date_from).days + 1
 357 | 
 358 |         talk_count = event.talks.count()
 359 |         accepted_count = event.submissions.filter(
 360 |             state=SubmissionStates.ACCEPTED
 361 |         ).count()
 362 |         confirmed_count = event.submissions.filter(
 363 |             state=SubmissionStates.CONFIRMED
 364 |         ).count()
 365 |         rejected_submission_count = event.submissions.filter(
 366 |             state=SubmissionStates.REJECTED
 367 |         ).count()
 368 |         submission_count = event.submissions.count()
 369 |         pending_state_submissions = event.submissions.filter(
 370 |             pending_state__isnull=False
 371 |         ).count()
 372 |         if talk_count or accepted_count:
 373 |             result["tiles"].append(
 374 |                 {
 375 |                     # Don’t show 0 here for events that do not use the scheduling
 376 |                     # component, instead show accepted + confirmed
 377 |                     "large": talk_count or (accepted_count + confirmed_count),
 378 |                     "small": ngettext_lazy("session", "sessions", talk_count),
 379 |                     "url": event.orga_urls.submissions
 380 |                     + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
 381 |                     "priority": 55,
 382 |                     "legend": [
 383 |                         {
 384 |                             "count": confirmed_count,
 385 |                             "label": _("confirmed"),
 386 |                             "color": "success",
 387 |                             "url": event.orga_urls.submissions
 388 |                             + f"?state={SubmissionStates.CONFIRMED}",
 389 |                         },
 390 |                         {
 391 |                             "count": accepted_count,
 392 |                             "label": _("unconfirmed"),
 393 |                             "color": "danger" if accepted_count else "neutral",
 394 |                             "url": event.orga_urls.submissions
 395 |                             + f"?state={SubmissionStates.ACCEPTED}",
 396 |                         },
 397 |                     ],
 398 |                 }
 399 |             )
 400 |         if submission_count:
 401 |             result["tiles"].append(
 402 |                 {
 403 |                     "large": submission_count,
 404 |                     "small": ngettext_lazy("proposal", "proposals", submission_count),
 405 |                     "url": event.orga_urls.submissions,
 406 |                     "priority": 60,
 407 |                     "legend": [
 408 |                         {
 409 |                             "count": accepted_count + confirmed_count,
 410 |                             "label": _("accepted"),
 411 |                             "color": "success",
 412 |                             "url": event.orga_urls.submissions
 413 |                             + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
 414 |                         },
 415 |                         {
 416 |                             "count": rejected_submission_count,
 417 |                             "label": _("rejected"),
 418 |                             "color": "neutral",
 419 |                             "url": event.orga_urls.submissions
 420 |                             + f"?state={SubmissionStates.REJECTED}",
 421 |                         },
 422 |                     ],
 423 |                 }
 424 |             )
 425 |         speaker_count = event.speakers.count()
 426 |         if speaker_count:
 427 |             result["tiles"].append(
 428 |                 {
 429 |                     "large": speaker_count,
 430 |                     "small": ngettext_lazy("speaker", "speakers", speaker_count),
 431 |                     "url": event.orga_urls.speakers + "?role=speaker",
 432 |                     "priority": 56,
 433 |                 }
 434 |             )
 435 |         else:
 436 |             submitter_count = submitters_for_event(event, include_bare=True).count()
 437 |             result["tiles"].append(
 438 |                 {
 439 |                     "large": submitter_count,
 440 |                     "small": ngettext_lazy("submitter", "submitters", submitter_count),
 441 |                     "url": event.orga_urls.speakers,
 442 |                     "priority": 60,
 443 |                 }
 444 |             )
 445 |         count = event.queued_mails.filter(state=QueuedMailStates.SENT).count()
 446 |         result["tiles"].append(
 447 |             {
 448 |                 "large": count,
 449 |                 "small": ngettext_lazy("sent email", "sent emails", count),
 450 |                 "url": event.orga_urls.sent_mails,
 451 |                 "priority": 80,
 452 |             }
 453 |         )
 454 |         result["tiles"] += self.get_review_tiles()
 455 |         result["tiles"] += self.get_plugin_tiles()
 456 |         result["tiles"].sort(key=lambda tile: tile.get("priority") or 100)
 457 |         result["activation_blockers"] = (
 458 |             activation_blockers(event, check=True, request=self.request)[0]
 459 |             if can_change_settings and not event.is_public
 460 |             else []
 461 |         )
 462 |         result["attention_items"] = self.get_attention_items(
 463 |             can_change_settings,
 464 |             {"pending": pending_state_submissions, "accepted": accepted_count},
 465 |         )
 466 |         return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_context_data(self, **kwargs)`
- Đường dẫn import: `pretalx.orga.views.dashboard`
- Thuộc lớp: `EventDashboardView(EventPermissionRequired, TemplateView)`
- Thuộc tính `self` được đọc/gán: `self.get_attention_items`, `self.get_cfp_tiles`, `self.get_plugin_tiles`, `self.get_review_tiles`, `self.request`
- Hàm/phương thức được gọi: `_`, `_now.date`, `activation_blockers`, `event.queued_mails.filter`, `event.queued_mails.filter(state=QueuedMailStates.SENT).count`, `event.speakers.count`, `event.submissions.count`, `event.submissions.filter`, `event.submissions.filter(pending_state__isnull=False).count`, `event.submissions.filter(state=SubmissionStates.ACCEPTED).c…`, `event.submissions.filter(state=SubmissionStates.CONFIRMED).…`, `event.submissions.filter(state=SubmissionStates.REJECTED).c…`, `event.talks.count`, `ngettext_lazy`, `now`, `result['tiles'].append`, `result['tiles'].sort`, `self.get_attention_items`, `self.get_cfp_tiles`, `self.get_plugin_tiles`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.timezone import now`
  - `from django.utils.translation import gettext_lazy as _`
  - `from django.utils.translation import ngettext_lazy`
  - `from pretalx.event.domain.event import activation_blockers`
  - `from pretalx.mail.enums import QueuedMailStates`
  - `from pretalx.person.domain.queries.profile import submitters_for_event`
  - `from pretalx.submission.models import SubmissionStates`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.dashboard import EventDashboardView; EventDashboardView.get_context_data(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): submitters_for_event(event, include_bare=True).count, activation_blockers, submitters_for_event | phương thức lớp cha qua super() (thay bằng stub): super().get_context_data | phương thức/thuộc tính của self/cls (đối tượng giả): self.request.user.has_perm, self.get_cfp_tiles, self.get_review_tiles, self.get_plugin_tiles, self.get_attention_items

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

### V2-036 `EventDashboardView.get_context_data`
`orga/views/dashboard.py:314-466` · phương thức · CC 7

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
