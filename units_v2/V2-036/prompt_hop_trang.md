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
- Mã unit: `V2-036`
- Tên unit: `EventDashboardView.get_context_data`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/dashboard.py`, dòng `314`–`466`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 6 (Tổng nhánh C2: 12; N = 16, E = 21, V(G) = 7)

START → 1
1   L321–332: result = super().get_context_data(**kwargs) … if today < event.date_from:   đúng → 2   sai → 3
2   L333–334: days = (event.date_from - today).days … result["tiles"].append(   → 7
3   L343: elif today > event.date_to:   đúng → 4   sai → 5
4   L344–345: days = (today - event.date_to).days … result["tiles"].append(   → 7
5   L354: elif event.date_to != event.date_from:   đúng → 6   sai → 7
6   L355–356: result["running_day"] = (today - event.date_… … result["running_day_total"] = (event.date_to…   → 7
7   L358–372: talk_count = event.talks.count() … if talk_count or accepted_count:   đúng → 8   sai → 9
8   L373: result["tiles"].append(   → 9
9   L400: if submission_count:   đúng → 10   sai → 11
10  L401: result["tiles"].append(   → 11
11  L425–426: speaker_count = event.speakers.count() … if speaker_count:   đúng → 12   sai → 13
12  L427: result["tiles"].append(   → 14
13  L436–437: submitter_count = submitters_for_event(event… … result["tiles"].append(   → 14
14  L445–466: count = event.queued_mails.filter(state=Queu… … return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L332→L333 (Đúng)
  2. L332→L343 (Sai)
  3. L343→L344 (Đúng)
  4. L343→L354 (Sai)
  5. L354→L355 (Đúng)
  6. L354→L358 (Sai)
  7. L372→L373 (Đúng)
  8. L372→L400 (Sai)
  9. L400→L401 (Đúng)
  10. L400→L425 (Sai)
  11. L426→L427 (Đúng)
  12. L426→L436 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.dashboard`
- Chữ ký gọi: `def get_context_data(self, **kwargs)`
- Phương thức của lớp `EventDashboardView`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.dashboard import EventDashboardView; EventDashboardView.get_context_data(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): submitters_for_event(event, include_bare=True).count, activation_blockers, submitters_for_event | phương thức lớp cha qua super() (thay bằng stub): super().get_context_data | phương thức/thuộc tính của self/cls (đối tượng giả): self.request.user.has_perm, self.get_cfp_tiles, self.get_review_tiles, self.get_plugin_tiles, self.get_attention_items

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
| `V2-036-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
