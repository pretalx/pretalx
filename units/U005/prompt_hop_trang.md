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
- Mã unit: `U005`
- Tên unit: `_deserialize_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/changes.py`, dòng `63`–`163`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  63 | def _deserialize_changes(serialized: dict, event) -> dict:
  64 |     submission_codes = set()
  65 |     slot_ids = set()
  66 |     room_ids = set()
  67 | 
  68 |     for item in serialized["new_talks"] + serialized["canceled_talks"]:
  69 |         if item["submission_code"]:
  70 |             submission_codes.add(item["submission_code"])
  71 |         slot_ids.add(item["id"])
  72 | 
  73 |     for item in serialized["moved_talks"]:
  74 |         if item["submission_code"]:
  75 |             submission_codes.add(item["submission_code"])
  76 |         if item["new_slot_id"]:
  77 |             slot_ids.add(item["new_slot_id"])
  78 |         if item.get("new_room"):
  79 |             room_ids.add(item["new_room"])
  80 |         if item.get("old_room"):
  81 |             room_ids.add(item["old_room"])
  82 | 
  83 |     submissions_by_code = {}
  84 |     if submission_codes:
  85 |         submissions_by_code = {
  86 |             sub.code: sub
  87 |             for sub in Submission.objects.filter(code__in=submission_codes, event=event)
  88 |             .select_related("event")
  89 |             .with_sorted_speakers()
  90 |         }
  91 | 
  92 |     slots_by_id = {}
  93 |     if slot_ids:
  94 |         slots_by_id = {
  95 |             slot.id: slot
  96 |             for slot in TalkSlot.objects.filter(id__in=slot_ids).select_related(
  97 |                 "submission", "room", "schedule"
  98 |             )
  99 |         }
 100 | 
 101 |     rooms_by_id = {}
 102 |     if room_ids:
 103 |         rooms_by_id = {
 104 |             room.id: room for room in Room.objects.filter(id__in=room_ids, event=event)
 105 |         }
 106 | 
 107 |     changes = {
 108 |         "count": serialized["count"],
 109 |         "action": serialized["action"],
 110 |         "new_talks": [],
 111 |         "canceled_talks": [],
 112 |         "moved_talks": [],
 113 |     }
 114 | 
 115 |     for item in serialized["new_talks"]:
 116 |         slot = slots_by_id.get(item["id"])
 117 |         if slot:
 118 |             submission = submissions_by_code.get(item["submission_code"])
 119 |             if submission:
 120 |                 slot.submission = submission
 121 |             changes["new_talks"].append(slot)
 122 | 
 123 |     for item in serialized["canceled_talks"]:
 124 |         slot = slots_by_id.get(item["id"])
 125 |         if slot:
 126 |             submission = submissions_by_code.get(item["submission_code"])
 127 |             if submission:
 128 |                 slot.submission = submission
 129 |             changes["canceled_talks"].append(slot)
 130 | 
 131 |     for item in serialized["moved_talks"]:
 132 |         submission = (
 133 |             submissions_by_code.get(item["submission_code"])
 134 |             if item["submission_code"]
 135 |             else None
 136 |         )
 137 |         new_slot = slots_by_id.get(item["new_slot_id"]) if item["new_slot_id"] else None
 138 | 
 139 |         if submission:
 140 |             old_room = None
 141 |             new_room = None
 142 |             if item.get("new_room"):
 143 |                 new_room = rooms_by_id.get(item["new_room"])
 144 |             if item.get("old_room"):
 145 |                 old_room = rooms_by_id.get(item["old_room"])
 146 | 
 147 |             changes["moved_talks"].append(
 148 |                 {
 149 |                     "submission": submission,
 150 |                     "old_start": (
 151 |                         parse_datetime(item["old_start"]) if item["old_start"] else None
 152 |                     ),
 153 |                     "new_start": (
 154 |                         parse_datetime(item["new_start"]) if item["new_start"] else None
 155 |                     ),
 156 |                     "old_room": old_room,
 157 |                     "new_room": new_room,
 158 |                     "new_info": item["new_info"],
 159 |                     "new_slot": new_slot,
 160 |                 }
 161 |             )
 162 | 
 163 |     return changes
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 20 (Tổng nhánh C2: 40; N = 41, E = 60, V(G) = 21)

START → 1
1   L64–66: submission_codes = set() … room_ids = set()   → 2
2   L68: for item in serialized["new_talks"] + serialized["canceled_talks"]:   lặp → 3   thoát vòng lặp → 6
3   L69: if item["submission_code"]:   đúng → 4   sai → 5
4   L70: submission_codes.add(item["submission_code"])   → 5
5   L71: slot_ids.add(item["id"])   → 2
6   L73: for item in serialized["moved_talks"]:   thoát vòng lặp → 15   lặp → 7
7   L74: if item["submission_code"]:   đúng → 8   sai → 9
8   L75: submission_codes.add(item["submission_code"])   → 9
9   L76: if item["new_slot_id"]:   đúng → 10   sai → 11
10  L77: slot_ids.add(item["new_slot_id"])   → 11
11  L78: if item.get("new_room"):   đúng → 12   sai → 13
12  L79: room_ids.add(item["new_room"])   → 13
13  L80: if item.get("old_room"):   đúng → 14   sai → 6
14  L81: room_ids.add(item["old_room"])   → 6
15  L83–84: submissions_by_code = {} … if submission_codes:   đúng → 16   sai → 17
16  L85: submissions_by_code = {   → 17
17  L92–93: slots_by_id = {} … if slot_ids:   đúng → 18   sai → 19
18  L94: slots_by_id = {   → 19
19  L101–102: rooms_by_id = {} … if room_ids:   đúng → 20   sai → 21
20  L103: rooms_by_id = {   → 21
21  L107: changes = {   → 22
22  L115: for item in serialized["new_talks"]:   lặp → 23   thoát vòng lặp → 27
23  L116–117: slot = slots_by_id.get(item["id"]) … if slot:   sai → 22   đúng → 24
24  L118–119: submission = submissions_by_code.get(item["s… … if submission:   đúng → 25   sai → 26
25  L120: slot.submission = submission   → 26
26  L121: changes["new_talks"].append(slot)   → 22
27  L123: for item in serialized["canceled_talks"]:   lặp → 28   thoát vòng lặp → 32
28  L124–125: slot = slots_by_id.get(item["id"]) … if slot:   sai → 27   đúng → 29
29  L126–127: submission = submissions_by_code.get(item["s… … if submission:   đúng → 30   sai → 31
30  L128: slot.submission = submission   → 31
31  L129: changes["canceled_talks"].append(slot)   → 27
32  L131: for item in serialized["moved_talks"]:   lặp → 33   thoát vòng lặp → 39
33  L132–139: submission = ( … if submission:   sai → 32   đúng → 34
34  L140–142: old_room = None … if item.get("new_room"):   đúng → 35   sai → 36
35  L143: new_room = rooms_by_id.get(item["new_room"])   → 36
36  L144: if item.get("old_room"):   đúng → 37   sai → 38
37  L145: old_room = rooms_by_id.get(item["old_room"])   → 38
38  L147: changes["moved_talks"].append(   → 32
39  L163: return changes   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L68→L69 (lặp)
  2. L68→L73 (thoát vòng lặp)
  3. L69→L70 (Đúng)
  4. L69→L71 (Sai)
  5. L73→L74 (lặp)
  6. L73→L83 (thoát vòng lặp)
  7. L74→L75 (Đúng)
  8. L74→L76 (Sai)
  9. L76→L77 (Đúng)
  10. L76→L78 (Sai)
  11. L78→L79 (Đúng)
  12. L78→L80 (Sai)
  13. L80→L73 (Sai)
  14. L80→L81 (Đúng)
  15. L84→L85 (Đúng)
  16. L84→L92 (Sai)
  17. L93→L101 (Sai)
  18. L93→L94 (Đúng)
  19. L102→L103 (Đúng)
  20. L102→L107 (Sai)
  21. L115→L116 (lặp)
  22. L115→L123 (thoát vòng lặp)
  23. L117→L115 (Sai)
  24. L117→L118 (Đúng)
  25. L119→L120 (Đúng)
  26. L119→L121 (Sai)
  27. L123→L124 (lặp)
  28. L123→L131 (thoát vòng lặp)
  29. L125→L123 (Sai)
  30. L125→L126 (Đúng)
  31. L127→L128 (Đúng)
  32. L127→L129 (Sai)
  33. L131→L132 (lặp)
  34. L131→L163 (thoát vòng lặp)
  35. L139→L131 (Sai)
  36. L139→L140 (Đúng)
  37. L142→L143 (Đúng)
  38. L142→L144 (Sai)
  39. L144→L145 (Đúng)
  40. L144→L147 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U005_deserialize_changes.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.domain.changes`
- Chữ ký gọi: `def _deserialize_changes(serialized: dict, event) -> dict`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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
| `U005-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U005_deserialize_changes.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
