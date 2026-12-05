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
- Mã unit: `U028`
- Tên unit: `get_talk_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `20`–`135`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  20 | def get_talk_warnings(
  21 |     schedule,
  22 |     talk,
  23 |     with_speakers=True,
  24 |     room_avails=None,
  25 |     room_overlap_ids=None,
  26 |     speaker_overlaps_by_talk=None,
  27 | ) -> list:
  28 |     """A list of warnings that apply to this slot.
  29 | 
  30 |     Warnings are dictionaries with a ``type`` (``room`` or
  31 |     ``speaker``, for now) and a ``message`` fit for public display.
  32 |     This only considers availability based warnings.
  33 | 
  34 |     ``room_overlap_ids`` and ``speaker_overlaps_by_talk`` short-circuit
  35 |     the per-talk overlap queries when warnings are fetched in bulk.
  36 |     """
  37 |     if not talk.start or not talk.submission or not talk.room:
  38 |         return []
  39 |     warnings = []
  40 |     warnings.extend(_signup_capacity_warnings(talk))
  41 |     availability = talk.as_availability
  42 |     url = talk.submission.orga_urls.base
  43 |     if schedule.use_room_availabilities:
  44 |         if room_avails is None:
  45 |             room_avails = talk.room.full_availability
  46 |         if room_avails and not any(
  47 |             room_availability.contains(availability)
  48 |             for room_availability in room_avails
  49 |         ):
  50 |             warnings.append(
  51 |                 {
  52 |                     "type": "room",
  53 |                     "message": str(
  54 |                         _("Room {room_name} is not available at the scheduled time.")
  55 |                     ).format(
  56 |                         room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}"
  57 |                     ),
  58 |                     "url": url,
  59 |                 }
  60 |             )
  61 |     if room_overlap_ids is not None:
  62 |         overlaps = talk.pk in room_overlap_ids
  63 |     else:
  64 |         overlaps = (
  65 |             TalkSlot.objects.filter(
  66 |                 schedule=schedule,
  67 |                 room=talk.room,
  68 |                 start__lt=talk.real_end,
  69 |                 end__gt=talk.start,
  70 |             )
  71 |             .exclude(pk=talk.pk)
  72 |             .exists()
  73 |         )
  74 |     if overlaps:
  75 |         warnings.append(
  76 |             {
  77 |                 "type": "room_overlap",
  78 |                 "message": _(
  79 |                     "Another session in the same room overlaps with this one."
  80 |                 ),
  81 |                 "url": url,
  82 |             }
  83 |         )
  84 | 
  85 |     for speaker in talk.submission.sorted_speakers:
  86 |         if with_speakers:
  87 |             speaker_avails = speaker.full_availability
  88 |             if speaker_avails and not any(
  89 |                 speaker_availability.contains(availability)
  90 |                 for speaker_availability in speaker_avails
  91 |             ):
  92 |                 warnings.append(
  93 |                     {
  94 |                         "type": "speaker",
  95 |                         "speaker": {
  96 |                             "name": speaker.get_display_name(),
  97 |                             "code": speaker.code,
  98 |                         },
  99 |                         "message": str(
 100 |                             _("{speaker} is not available at the scheduled time.")
 101 |                         ).format(speaker=speaker.get_display_name()),
 102 |                         "url": url,
 103 |                     }
 104 |                 )
 105 |         if speaker_overlaps_by_talk is not None:
 106 |             overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.pk, ())
 107 |         else:
 108 |             overlaps = (
 109 |                 TalkSlot.objects.filter(
 110 |                     schedule=schedule,
 111 |                     submission__speakers=speaker,
 112 |                     start__lt=talk.real_end,
 113 |                     end__gt=talk.start,
 114 |                 )
 115 |                 .exclude(pk=talk.pk)
 116 |                 .exists()
 117 |             )
 118 |         if overlaps:
 119 |             warnings.append(
 120 |                 {
 121 |                     "type": "speaker",
 122 |                     "speaker": {
 123 |                         "name": speaker.get_display_name(),
 124 |                         "code": speaker.code,
 125 |                     },
 126 |                     "message": str(
 127 |                         _(
 128 |                             "{speaker} is scheduled for another session at the same time."
 129 |                         )
 130 |                     ).format(speaker=speaker.get_display_name()),
 131 |                     "url": url,
 132 |                 }
 133 |             )
 134 | 
 135 |     return warnings
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 24, E = 34, V(G) = 12)

START → 1
1   L37: if not talk.start or not talk.submission or not talk.room:   đúng → 2   sai → 3
2   L38: return []   → EXIT
3   L39–43: warnings = [] … if schedule.use_room_availabilities:   đúng → 4   sai → 8
4   L44: if room_avails is None:   đúng → 5   sai → 6
5   L45: room_avails = talk.room.full_availability   → 6
6   L46: if room_avails and not any(   đúng → 7   sai → 8
7   L50: warnings.append(   → 8
8   L61: if room_overlap_ids is not None:   sai → 10   đúng → 9
9   L62: overlaps = talk.pk in room_overlap_ids   → 11
10  L64: overlaps = (   → 11
11  L74: if overlaps:   đúng → 12   sai → 13
12  L75: warnings.append(   → 13
13  L85: for speaker in talk.submission.sorted_speakers:   lặp → 14   thoát vòng lặp → 22
14  L86: if with_speakers:   đúng → 15   sai → 17
15  L87–88: speaker_avails = speaker.full_availability … if speaker_avails and not any(   đúng → 16   sai → 17
16  L92: warnings.append(   → 17
17  L105: if speaker_overlaps_by_talk is not None:   đúng → 18   sai → 19
18  L106: overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.pk, ())   → 20
19  L108: overlaps = (   → 20
20  L118: if overlaps:   sai → 13   đúng → 21
21  L119: warnings.append(   → 13
22  L135: return warnings   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L37→L38 (Đúng)
  2. L37→L39 (Sai)
  3. L43→L44 (Đúng)
  4. L43→L61 (Sai)
  5. L44→L45 (Đúng)
  6. L44→L46 (Sai)
  7. L46→L50 (Đúng)
  8. L46→L61 (Sai)
  9. L61→L62 (Đúng)
  10. L61→L64 (Sai)
  11. L74→L75 (Đúng)
  12. L74→L85 (Sai)
  13. L85→L135 (thoát vòng lặp)
  14. L85→L86 (lặp)
  15. L86→L105 (Sai)
  16. L86→L87 (Đúng)
  17. L88→L105 (Sai)
  18. L88→L92 (Đúng)
  19. L105→L106 (Đúng)
  20. L105→L108 (Sai)
  21. L118→L119 (Đúng)
  22. L118→L85 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U028_get_talk_warnings.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Chữ ký gọi: `def get_talk_warnings(schedule, talk, with_speakers=True, room_avails=None, room_overlap_ids=None, speaker_overlaps_by_talk=None) -> list`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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
| `U028-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U028_get_talk_warnings.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
