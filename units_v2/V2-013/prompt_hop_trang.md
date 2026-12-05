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
- Mã unit: `V2-013`
- Tên unit: `TalkSlotViewSet.get_queryset`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/schedule.py`, dòng `312`–`379`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 312 |     def get_queryset(self):
 313 |         if not self.event:
 314 |             return self.queryset
 315 | 
 316 |         if self.is_orga:
 317 |             queryset = TalkSlot.objects.filter(schedule__event=self.event)
 318 |         else:
 319 |             queryset = public_talk_slots(self.event)
 320 |         queryset = queryset.select_related("room", "schedule")
 321 |         expand = self.request.query_params.get("expand", "")
 322 |         submission_expanded = any(
 323 |             f.strip() == "submission" or f.strip().startswith("submission.")
 324 |             for f in expand.split(",")
 325 |         )
 326 |         if self.action == "list":
 327 |             submission_qs = Submission.objects.all()
 328 |             if not submission_expanded:
 329 |                 submission_qs = submission_qs.only(
 330 |                     "code", "duration", "submission_type", "event"
 331 |                 )
 332 |             else:
 333 |                 submission_qs = submission_qs.select_related(
 334 |                     "event", "submission_type", "track"
 335 |                 )
 336 |             queryset = queryset.prefetch_related(
 337 |                 Prefetch("submission", queryset=submission_qs),
 338 |                 "submission__event",
 339 |                 "schedule__event",
 340 |             )
 341 |         else:
 342 |             queryset = queryset.select_related(
 343 |                 "submission",
 344 |                 "submission__event",
 345 |                 "submission__submission_type",
 346 |                 "submission__track",
 347 |                 "schedule__event",
 348 |             )
 349 | 
 350 |         if submission_expanded:
 351 |             queryset = queryset.prefetch_related(
 352 |                 sorted_speakers_prefetch("submission__"),
 353 |                 "submission__tags",
 354 |                 "submission__resources",
 355 |             )
 356 |         if fields := self.check_expanded_fields(
 357 |             "submission.track", "submission.submission_type"
 358 |         ):
 359 |             fields = [f.replace(".", "__") for f in fields]
 360 |             if self.action == "list":
 361 |                 queryset = queryset.prefetch_related(*fields)
 362 |             else:
 363 |                 queryset = queryset.select_related(*fields)
 364 | 
 365 |         if self.action != "list":
 366 |             return queryset
 367 | 
 368 |         # In the list view, fall back to filtering by current schedule if there is no
 369 |         # other filter present.
 370 |         # If there is no current schedule, that means an empty response.
 371 |         filter_params = self.filterset_class.get_fields().keys()
 372 |         is_any_filter_active = any(
 373 |             param in self.request.query_params for param in filter_params
 374 |         )
 375 | 
 376 |         if not is_any_filter_active:
 377 |             queryset = queryset.filter(schedule=self.event.current_schedule)
 378 | 
 379 |         return queryset
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 24, E = 32, V(G) = 10)

START → 1
1   L313: if not self.event:   đúng → 2   sai → 3
2   L314: return self.queryset   → EXIT
3   L316: if self.is_orga:   đúng → 4   sai → 5
4   L317: queryset = TalkSlot.objects.filter(schedule__event=self.event)   → 6
5   L319: queryset = public_talk_slots(self.event)   → 6
6   L320–326: queryset = queryset.select_related("room", "… … if self.action == "list":   sai → 11   đúng → 7
7   L327–328: submission_qs = Submission.objects.all() … if not submission_expanded:   đúng → 8   sai → 9
8   L329: submission_qs = submission_qs.only(   → 10
9   L333: submission_qs = submission_qs.select_related(   → 10
10  L336: queryset = queryset.prefetch_related(   → 12
11  L342: queryset = queryset.select_related(   → 12
12  L350: if submission_expanded:   đúng → 13   sai → 14
13  L351: queryset = queryset.prefetch_related(   → 14
14  L356: if fields := self.check_expanded_fields(   đúng → 15   sai → 18
15  L359–360: fields = [f.replace(".", "__") for f in fiel… … if self.action == "list":   đúng → 16   sai → 17
16  L361: queryset = queryset.prefetch_related(*fields)   → 18
17  L363: queryset = queryset.select_related(*fields)   → 18
18  L365: if self.action != "list":   đúng → 19   sai → 20
19  L366: return queryset   → EXIT
20  L371–376: filter_params = self.filterset_class.get_fie… … if not is_any_filter_active:   đúng → 21   sai → 22
21  L377: queryset = queryset.filter(schedule=self.event.current_schedule)   → 22
22  L379: return queryset   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L313→L314 (Đúng)
  2. L313→L316 (Sai)
  3. L316→L317 (Đúng)
  4. L316→L319 (Sai)
  5. L326→L327 (Đúng)
  6. L326→L342 (Sai)
  7. L328→L329 (Đúng)
  8. L328→L333 (Sai)
  9. L350→L351 (Đúng)
  10. L350→L356 (Sai)
  11. L356→L359 (Đúng)
  12. L356→L365 (Sai)
  13. L360→L361 (Đúng)
  14. L360→L363 (Sai)
  15. L365→L366 (Đúng)
  16. L365→L371 (Sai)
  17. L376→L377 (Đúng)
  18. L376→L379 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.api.views.schedule`
- Chữ ký gọi: `def get_queryset(self)`
- Phương thức của lớp `TalkSlotViewSet`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.api.views.schedule import TalkSlotViewSet; TalkSlotViewSet.get_queryset(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): public_talk_slots, sorted_speakers_prefetch | truy cập CSDL qua ORM/transaction (thay bằng stub): TalkSlot.objects.filter, Submission.objects.all, Prefetch | phương thức/thuộc tính của self/cls (đối tượng giả): self.request.query_params.get, self.filterset_class.get_fields().keys, self.check_expanded_fields, self.filterset_class.get_fields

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
| `V2-013-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
