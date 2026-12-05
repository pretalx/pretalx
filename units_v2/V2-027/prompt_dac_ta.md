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
- Mã unit: `V2-027`
- Tên unit: `compute_signup_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `353`–`449` · Độ phức tạp (CC): `8`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 353 | def compute_signup_warnings(schedule) -> dict:
 354 |     result = {
 355 |         "signup_room_too_large": [],
 356 |         "signup_no_capacity": [],
 357 |         "signup_overfull": [],
 358 |         "signup_dropped_with_attendees": [],
 359 |     }
 360 |     no_capacity_slots = schedule.talks.filter(
 361 |         submission__isnull=False,
 362 |         submission__attendee_signup_capacity__isnull=True,
 363 |         room__isnull=False,
 364 |         room__capacity__isnull=True,
 365 |         start__isnull=False,
 366 |     ).select_related(
 367 |         "submission",
 368 |         "submission__event",
 369 |         "submission__submission_type",
 370 |         "submission__track",
 371 |         "room",
 372 |         "room__event",
 373 |     )
 374 |     no_capacity_slots = annotate_slot_requires_signup(no_capacity_slots).filter(
 375 |         _annotated_requires_signup=True
 376 |     )
 377 |     for slot in no_capacity_slots:
 378 |         result["signup_no_capacity"].append(
 379 |             {"submission": slot.submission, "slot": slot}
 380 |         )
 381 |     scheduled_slots = schedule.talks.filter(
 382 |         submission__isnull=False,
 383 |         room__isnull=False,
 384 |         start__isnull=False,
 385 |         room__capacity__isnull=False,
 386 |     ).select_related(
 387 |         "submission",
 388 |         "submission__event",
 389 |         "submission__submission_type",
 390 |         "submission__track",
 391 |         "room",
 392 |     )
 393 |     scheduled_slots = annotate_slot_confirmed_signup_count(
 394 |         annotate_slot_requires_signup(scheduled_slots)
 395 |     ).filter(_annotated_requires_signup=True)
 396 |     for slot in scheduled_slots:
 397 |         submission = slot.submission
 398 |         room_capacity = slot.room.capacity
 399 |         explicit_capacity = submission.attendee_signup_capacity
 400 |         current_capacity = (
 401 |             explicit_capacity if explicit_capacity is not None else room_capacity
 402 |         )
 403 |         signup_count = getattr(slot, "_annotated_confirmed_signup_count", 0)
 404 |         if room_capacity > current_capacity:
 405 |             result["signup_room_too_large"].append(
 406 |                 {
 407 |                     "submission": submission,
 408 |                     "slot": slot,
 409 |                     "room_capacity": room_capacity,
 410 |                     "current_capacity": current_capacity,
 411 |                 }
 412 |             )
 413 |         # The opposite case (room < capacity) is handled per-talk by
 414 |         # ``_signup_capacity_warnings`` so it appears in the editor.
 415 |         if signup_count > room_capacity:
 416 |             result["signup_overfull"].append(
 417 |                 {
 418 |                     "submission": submission,
 419 |                     "slot": slot,
 420 |                     "room_capacity": room_capacity,
 421 |                     "signup_count": signup_count,
 422 |                 }
 423 |             )
 424 |     previous = schedule.previous_schedule
 425 |     if previous:
 426 |         previous_submission_ids = set(
 427 |             previous.scheduled_talks.values_list("submission_id", flat=True)
 428 |         )
 429 |         current_submission_ids = set(
 430 |             schedule.talks.filter(
 431 |                 submission__isnull=False,
 432 |                 submission__state=SubmissionStates.CONFIRMED,
 433 |                 room__isnull=False,
 434 |                 start__isnull=False,
 435 |             ).values_list("submission_id", flat=True)
 436 |         )
 437 |         dropped_ids = previous_submission_ids - current_submission_ids
 438 |         if dropped_ids:
 439 |             dropped = annotate_confirmed_signup_count(
 440 |                 Submission.objects.filter(pk__in=dropped_ids).select_related("event")
 441 |             ).filter(_annotated_confirmed_signup_count__gt=0)
 442 |             for submission in dropped:
 443 |                 signup_count = getattr(
 444 |                     submission, "_annotated_confirmed_signup_count", 0
 445 |                 )
 446 |                 result["signup_dropped_with_attendees"].append(
 447 |                     {"submission": submission, "signup_count": signup_count}
 448 |                 )
 449 |     return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def compute_signup_warnings(schedule) -> dict`
- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Hàm/phương thức được gọi: `Submission.objects.filter`, `Submission.objects.filter(pk__in=dropped_ids).select_related`, `annotate_confirmed_signup_count`, `annotate_confirmed_signup_count(Submission.objects.filter(p…`, `annotate_slot_confirmed_signup_count`, `annotate_slot_confirmed_signup_count(annotate_slot_requires…`, `annotate_slot_requires_signup`, `annotate_slot_requires_signup(no_capacity_slots).filter`, `getattr`, `previous.scheduled_talks.values_list`, `result['signup_dropped_with_attendees'].append`, `result['signup_no_capacity'].append`, `result['signup_overfull'].append`, `result['signup_room_too_large'].append`, `schedule.talks.filter`, `schedule.talks.filter(submission__isnull=False, room__isnul…`, `schedule.talks.filter(submission__isnull=False, submission_…`, `set`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from pretalx.submission.domain.queries.submission import annotate_confirmed_signup_count`
  - `from pretalx.submission.domain.queries.submission import annotate_slot_confirmed_signup_count`
  - `from pretalx.submission.domain.queries.submission import annotate_slot_requires_signup`
  - `from pretalx.submission.enums import SubmissionStates`
  - `from pretalx.submission.models import Submission`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.schedule.domain.warnings import compute_signup_warnings; compute_signup_warnings(...)`
- Số lời gọi cần thay bằng stub: `8` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): annotate_slot_requires_signup(no_capacity_slots).filter, annotate_slot_confirmed_signup_count(annotate_slot_requires…, annotate_slot_requires_signup, annotate_slot_confirmed_signup_count, annotate_confirmed_signup_count(Submission.objects.filter(p…, annotate_confirmed_signup_count | truy cập CSDL qua ORM/transaction (thay bằng stub): Submission.objects.filter(pk__in=dropped_ids).select_related, Submission.objects.filter | gọi trên tham số đầu vào (driver truyền đối tượng giả): schedule.talks.filter(submission__isnull=False, submission_…, schedule.talks.filter(submission__isnull=False, room__isnul…, schedule.talks.filter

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

### V2-027 `compute_signup_warnings`
`schedule/domain/warnings.py:353-449` · hàm · CC 8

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
