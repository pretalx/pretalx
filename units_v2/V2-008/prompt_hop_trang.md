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
- Mã unit: `V2-008`
- Tên unit: `ScheduleData.data`
- Loại: `thuộc tính (@property / @cached_property)`
- Vị trí: `src/pretalx/schedule/interfaces/exporters.py`, dòng `65`–`147`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  64 |     @cached_property
  65 |     def data(self):
  66 |         event = self.event
  67 |         schedule = self.schedule
  68 | 
  69 |         base_qs = (
  70 |             schedule.talks.all()
  71 |             if self.with_accepted
  72 |             else schedule.talks.filter(is_visible=True)
  73 |         ).filter(self.talks_filter or Q())
  74 |         talks = (
  75 |             base_qs.select_related(
  76 |                 "submission",
  77 |                 "submission__event",
  78 |                 "submission__submission_type",
  79 |                 "submission__track",
  80 |                 "room",
  81 |             )
  82 |             .with_sorted_speakers()
  83 |             .order_by("start")
  84 |         )
  85 |         if self.with_resources:
  86 |             talks = talks.prefetch_related("submission__resources")
  87 |         if self.with_tags:
  88 |             talks = talks.prefetch_related("submission__tags")
  89 |         if event.get_feature_flag("attendee_signup"):
  90 |             talks = annotate_slot_signup_status(talks)
  91 |         data = {
  92 |             current_date.date(): {
  93 |                 "index": index + 1,
  94 |                 "start": current_date.replace(hour=DAY_START_HOUR, minute=0).astimezone(
  95 |                     event.tz
  96 |                 ),
  97 |                 "end": current_date.replace(
  98 |                     hour=DAY_START_HOUR - 1, minute=59
  99 |                 ).astimezone(event.tz)
 100 |                 + dt.timedelta(days=1),
 101 |                 "first_start": None,
 102 |                 "last_end": None,
 103 |                 "rooms": {},
 104 |             }
 105 |             for index, current_date in enumerate(
 106 |                 event.datetime_from + dt.timedelta(days=days)
 107 |                 for days in range((event.date_to - event.date_from).days + 1)
 108 |             )
 109 |         }
 110 | 
 111 |         for talk in talks:
 112 |             if (
 113 |                 not talk.start
 114 |                 or not talk.room
 115 |                 or (not talk.submission and not self.with_breaks)
 116 |             ):
 117 |                 continue
 118 |             talk_date = talk.local_start.date()
 119 |             if talk.local_start.hour < 3 and talk_date != event.date_from:
 120 |                 talk_date -= dt.timedelta(days=1)
 121 |             day_data = data.get(talk_date)
 122 |             if not day_data:
 123 |                 continue
 124 |             if str(talk.room.name) not in day_data["rooms"]:
 125 |                 day_data["rooms"][str(talk.room.name)] = {
 126 |                     "id": talk.room.id,
 127 |                     "guid": talk.room.uuid,
 128 |                     "name": talk.room.name,
 129 |                     "description": talk.room.description,
 130 |                     "position": talk.room.position,
 131 |                     "talks": [talk],
 132 |                 }
 133 |             else:
 134 |                 day_data["rooms"][str(talk.room.name)]["talks"].append(talk)
 135 |             if not day_data["first_start"] or talk.start < day_data["first_start"]:
 136 |                 day_data["first_start"] = talk.start
 137 |             if not day_data["last_end"] or talk.local_end > day_data["last_end"]:
 138 |                 day_data["last_end"] = talk.local_end
 139 | 
 140 |         for day in data.values():
 141 |             day["rooms"] = sorted(
 142 |                 day["rooms"].values(),
 143 |                 key=lambda room: (
 144 |                     room["position"] if room["position"] is not None else room["id"]
 145 |                 ),
 146 |             )
 147 |         return data.values()
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 26, E = 36, V(G) = 12)

START → 1
1   L66–85: event = self.event … if self.with_resources:   đúng → 2   sai → 3
2   L86: talks = talks.prefetch_related("submission__resources")   → 3
3   L87: if self.with_tags:   đúng → 4   sai → 5
4   L88: talks = talks.prefetch_related("submission__tags")   → 5
5   L89: if event.get_feature_flag("attendee_signup"):   đúng → 6   sai → 7
6   L90: talks = annotate_slot_signup_status(talks)   → 7
7   L91: data = {   → 8
8   L111: for talk in talks:   thoát vòng lặp → 22   lặp → 9
9   L112: if (   đúng → 10   sai → 11
10  L117: continue   → 8
11  L118–119: talk_date = talk.local_start.date() … if talk.local_start.hour < 3 and talk_date !…   đúng → 12   sai → 13
12  L120: talk_date -= dt.timedelta(days=1)   → 13
13  L121–122: day_data = data.get(talk_date) … if not day_data:   đúng → 14   sai → 15
14  L123: continue   → 8
15  L124: if str(talk.room.name) not in day_data["rooms"]:   đúng → 16   sai → 17
16  L125: day_data["rooms"][str(talk.room.name)] = {   → 18
17  L134: day_data["rooms"][str(talk.room.name)]["talks"].append(talk)   → 18
18  L135: if not day_data["first_start"] or talk.start < day_data["first_start"]:   đúng → 19   sai → 20
19  L136: day_data["first_start"] = talk.start   → 20
20  L137: if not day_data["last_end"] or talk.local_end > day_data["last_end"]:   đúng → 21   sai → 8
21  L138: day_data["last_end"] = talk.local_end   → 8
22  L140: for day in data.values():   lặp → 23   thoát vòng lặp → 24
23  L141: day["rooms"] = sorted(   → 22
24  L147: return data.values()   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L85→L86 (Đúng)
  2. L85→L87 (Sai)
  3. L87→L88 (Đúng)
  4. L87→L89 (Sai)
  5. L89→L90 (Đúng)
  6. L89→L91 (Sai)
  7. L111→L112 (lặp)
  8. L111→L140 (thoát vòng lặp)
  9. L112→L117 (Đúng)
  10. L112→L118 (Sai)
  11. L119→L120 (Đúng)
  12. L119→L121 (Sai)
  13. L122→L123 (Đúng)
  14. L122→L124 (Sai)
  15. L124→L125 (Đúng)
  16. L124→L134 (Sai)
  17. L135→L136 (Đúng)
  18. L135→L137 (Sai)
  19. L137→L111 (Sai)
  20. L137→L138 (Đúng)
  21. L140→L141 (lặp)
  22. L140→L147 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_008_ScheduleData_data.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.interfaces.exporters`
- Chữ ký gọi: `def data(self)`
- Phương thức của lớp `ScheduleData`
  - Hàm khởi tạo gốc: `def __init__(self, schedule, with_accepted=None, with_breaks=None, talks_filter=None, with_tags=None)`
- Nếu dùng đối tượng giả lập (`SimpleNamespace`), có thể gọi qua `<Class>.<tên_thuộc_tinh>.func(obj)` (với `@cached_property`) hoặc `fget(obj)` (với `@property`).
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.schedule.interfaces.exporters import ScheduleData; ScheduleData.data(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): annotate_slot_signup_status | truy cập CSDL qua ORM/transaction (thay bằng stub): Q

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
| `V2-008-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_008_ScheduleData_data.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
