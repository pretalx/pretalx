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
- Mã unit: `V2-002`
- Tên unit: `SubmissionOrgaForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/submission/interfaces/forms/submission.py`, dòng `320`–`417`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 17 (Tổng nhánh C2: 34; N = 37, E = 53, V(G) = 18)

START → 1
1   L321–324: self.event = event … if instance and not instance._state.adding:   đúng → 2   sai → 4
2   L325–332: slot = ( … if slot:   đúng → 3   sai → 4
3   L333: initial_slot = {   → 4
4   L338: if anonymise:   sai → 10   đúng → 5
5   L339–342: kwargs.pop("initial", None) … previous_data = instance.anonymised or {}   → 6
6   L343: for key in self._meta.fields:   lặp → 7   thoát vòng lặp → 9
7   L344–347: initial[key] = ( … if hasattr(initial[key], "all"): # Tags, for…   sai → 6   đúng → 8
8   L348: initial[key] = initial[key].all()   → 6
9   L349: kwargs["initial"] = initial   → 10
10  L350–353: kwargs["initial"] = kwargs.get("initial") or… … if "submission_type" in self.fields:   đúng → 11   sai → 12
11  L354: self.fields["submission_type"].queryset = self.event.submission_types.all()   → 12
12  L355: if not self.event.tags.exists():   đúng → 13   sai → 14
13  L356: self.fields.pop("tags", None)   → 16
14  L357: elif "tags" in self.fields:   đúng → 15   sai → 16
15  L358–359: self.fields["tags"].queryset = self.event.ta… … self.fields["tags"].required = False   → 16
16  L361: if self.instance._state.adding and not anonymise:   đúng → 17   sai → 18
17  L362–368: state_field = self.fields["state"] … state_field.initial = SubmissionStates.SUBMI…   → 19
18  L370: self.fields.pop("state", None)   → 19
19  L371: if (   đúng → 20   sai → 21
20  L375–388: self.fields["room"] = forms.ModelChoiceField( … self.fields["end"] = DateTimeField(   → 21
21  L394: if "abstract" in self.fields:   đúng → 22   sai → 23
22  L395: self.fields["abstract"].widget.attrs["rows"] = 2   → 23
23  L396: if not event.get_feature_flag("present_multiple_times"):   đúng → 24   sai → 25
24  L397: self.fields.pop("slot_count", None)   → 25
25  L398: if not event.has_active_tracks:   đúng → 26   sai → 27
26  L399: self.fields.pop("track", None)   → 29
27  L400: elif "track" in self.fields:   đúng → 28   sai → 29
28  L401: self.fields["track"].queryset = event.tracks.all()   → 29
29  L402: if "content_locale" in self.fields:   đúng → 30   sai → 33
30  L403: if len(event.content_locales) == 1:   đúng → 31   sai → 32
31  L404: self.fields.pop("content_locale")   → 33
32  L406: self.fields["content_locale"].choices = self.event.named_content_locales   → 33
33  L410: if (   đúng → 34   sai → 35
34  L416: self.fields["duration"].help_text += " " + str(phrases.base.duration_help)   → 35
35  L417: self._configure_attendee_signup_required()   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L324→L325 (Đúng)
  2. L324→L338 (Sai)
  3. L332→L333 (Đúng)
  4. L332→L338 (Sai)
  5. L338→L339 (Đúng)
  6. L338→L350 (Sai)
  7. L343→L344 (lặp)
  8. L343→L349 (thoát vòng lặp)
  9. L347→L343 (Sai)
  10. L347→L348 (Đúng)
  11. L353→L354 (Đúng)
  12. L353→L355 (Sai)
  13. L355→L356 (Đúng)
  14. L355→L357 (Sai)
  15. L357→L358 (Đúng)
  16. L357→L361 (Sai)
  17. L361→L362 (Đúng)
  18. L361→L370 (Sai)
  19. L371→L375 (Đúng)
  20. L371→L394 (Sai)
  21. L394→L395 (Đúng)
  22. L394→L396 (Sai)
  23. L396→L397 (Đúng)
  24. L396→L398 (Sai)
  25. L398→L399 (Đúng)
  26. L398→L400 (Sai)
  27. L400→L401 (Đúng)
  28. L400→L402 (Sai)
  29. L402→L403 (Đúng)
  30. L402→L410 (Sai)
  31. L403→L404 (Đúng)
  32. L403→L406 (Sai)
  33. L410→L416 (Đúng)
  34. L410→L417 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_002_SubmissionOrgaForm___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.submission.interfaces.forms.submission`
- Chữ ký gọi: `def __init__(self, event, anonymise=False, **kwargs)`
- Phương thức của lớp `SubmissionOrgaForm`
  - Hàm khởi tạo gốc: `def __init__(self, event, anonymise=False, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.forms.submission import SubmissionOrgaForm; SubmissionOrgaForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): DateTimeField, TalkSlot._meta.get_field | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._configure_attendee_signup_required, self.event.submission_types.all, self.event.tags.exists, self.fields.pop, self.event.tags.all | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get, kwargs['initial'].update, kwargs.pop, event.get_feature_flag, event.tracks.all, event.rooms.visible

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
| `V2-002-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_002_SubmissionOrgaForm___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
