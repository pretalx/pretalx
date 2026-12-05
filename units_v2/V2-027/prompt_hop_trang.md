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
- Mã unit: `V2-027`
- Tên unit: `compute_signup_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `353`–`449`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 17, E = 23, V(G) = 8)

START → 1
1   L354–374: result = { … no_capacity_slots = annotate_slot_requires_s…   → 2
2   L377: for slot in no_capacity_slots:   lặp → 3   thoát vòng lặp → 4
3   L378: result["signup_no_capacity"].append(   → 2
4   L381–393: scheduled_slots = schedule.talks.filter( … scheduled_slots = annotate_slot_confirmed_si…   → 5
5   L396: for slot in scheduled_slots:   thoát vòng lặp → 10   lặp → 6
6   L397–404: submission = slot.submission … if room_capacity > current_capacity:   đúng → 7   sai → 8
7   L405: result["signup_room_too_large"].append(   → 8
8   L415: if signup_count > room_capacity:   sai → 5   đúng → 9
9   L416: result["signup_overfull"].append(   → 5
10  L424–425: previous = schedule.previous_schedule … if previous:   đúng → 11   sai → 15
11  L426–438: previous_submission_ids = set( … if dropped_ids:   đúng → 12   sai → 15
12  L439: dropped = annotate_confirmed_signup_count(   → 13
13  L442: for submission in dropped:   lặp → 14   thoát vòng lặp → 15
14  L443–446: signup_count = getattr( … result["signup_dropped_with_attendees"].appe…   → 13
15  L449: return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L377→L378 (lặp)
  2. L377→L381 (thoát vòng lặp)
  3. L396→L397 (lặp)
  4. L396→L424 (thoát vòng lặp)
  5. L404→L405 (Đúng)
  6. L404→L415 (Sai)
  7. L415→L396 (Sai)
  8. L415→L416 (Đúng)
  9. L425→L426 (Đúng)
  10. L425→L449 (Sai)
  11. L438→L439 (Đúng)
  12. L438→L449 (Sai)
  13. L442→L443 (lặp)
  14. L442→L449 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Chữ ký gọi: `def compute_signup_warnings(schedule) -> dict`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.schedule.domain.warnings import compute_signup_warnings; compute_signup_warnings(...)`
- Số lời gọi cần thay bằng stub: `8` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): annotate_slot_requires_signup(no_capacity_slots).filter, annotate_slot_confirmed_signup_count(annotate_slot_requires…, annotate_slot_requires_signup, annotate_slot_confirmed_signup_count, annotate_confirmed_signup_count(Submission.objects.filter(p…, annotate_confirmed_signup_count | truy cập CSDL qua ORM/transaction (thay bằng stub): Submission.objects.filter(pk__in=dropped_ids).select_related, Submission.objects.filter | gọi trên tham số đầu vào (driver truyền đối tượng giả): schedule.talks.filter(submission__isnull=False, submission_…, schedule.talks.filter(submission__isnull=False, room__isnul…, schedule.talks.filter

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
| `V2-027-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_027_compute_signup_warnings.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
