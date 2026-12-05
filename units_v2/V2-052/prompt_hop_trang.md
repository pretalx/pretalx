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
- Mã unit: `V2-052`
- Tên unit: `Command.build_event`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/create_test_event.py`, dòng `54`–`132`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  54 |     def build_event(self, end_stage, slug):
  55 |         administrators = User.objects.filter(is_administrator=True)
  56 |         if not administrators:
  57 |             self.stdout.write(
  58 |                 self.style.ERROR(
  59 |                     'Please run the "init" command to create an administrator user.'
  60 |                 )
  61 |             )
  62 |             return None
  63 |         organiser, team = create_organiser_with_team(
  64 |             name="DemoCon Org", slug=f"{slug}org", users=administrators
  65 |         )
  66 |         match end_stage:
  67 |             case "cfp":
  68 |                 event_start = now() + dt.timedelta(days=35)
  69 |             case "review":
  70 |                 event_start = now() + dt.timedelta(days=25)
  71 |             case "over":
  72 |                 event_start = now() - dt.timedelta(days=10)
  73 |             case _:  # end_stage == 'schedule'
  74 |                 event_start = now() - dt.timedelta(days=1)
  75 |         self.bs = self.fake.bs()
  76 |         self.catch_phrase = self.fake.catch_phrase()
  77 |         intro = f"We provide a {self.catch_phrase.lower()} to {self.bs}."
  78 |         disclaimer = """This is an automatically generated event to test and showcase pretalx features.
  79 | Feel free to look around, but don\'t be alarmed if something doesn\'t quite make sense. You can always create your own free test event at [pretalx.com](https://pretalx.com)!"""
  80 |         with scopes_disabled():
  81 |             event = create_event(
  82 |                 organiser=organiser,
  83 |                 locales=["en"],
  84 |                 name="DemoCon",
  85 |                 slug=slug,
  86 |                 is_public=True,
  87 |                 date_from=event_start.date(),
  88 |                 date_to=event_start.date() + dt.timedelta(days=2),
  89 |                 timezone="Europe/Berlin",
  90 |                 email=self.fake.user_name() + "@example.org",
  91 |                 primary_color=None if settings.DEBUG else self.fake.hex_color(),
  92 |                 locale="en",
  93 |                 landing_page_text=f"# Welcome to DemoCon!\n\n{intro}\n\n{disclaimer}",
  94 |             )
  95 |         with scope(event=event):
  96 |             team.limit_events.add(event)
  97 |             SubmissionType.objects.create(
  98 |                 event=event, name="Workshop", default_duration=90
  99 |             )
 100 | 
 101 |             event.display_settings["header_pattern"] = random.choice(  # noqa: S311  -- test data
 102 |                 ("plain", "pcb", "bubbles", "signal", "topo", "graph")
 103 |             )
 104 |             event.save()
 105 | 
 106 |             for _ in range(self.fake.random_int(min=2, max=5)):
 107 |                 Track.objects.create(
 108 |                     event=event,
 109 |                     name=self.fake.catch_phrase().split()[0],
 110 |                     color=self.fake.hex_color(),
 111 |                 )
 112 |             state = "open" if end_stage == "cfp" else "closed"
 113 |             event.cfp.headline = f"DemoCon submissions are {state}!"
 114 |             track_text = "\n".join(f"- {track.name}" for track in event.tracks.all())
 115 |             event.cfp.text = f"""This is the Call for Participation for DemoCon!\n\n{intro}\n\n
 116 | 
 117 | We are always on the look-out for speakers who can provide {self.fake.bs()} – if that is you, please submit a talk or a workshop! We accept submissions for the following tracks:
 118 | 
 119 | {track_text}
 120 | 
 121 | We explicitly encourage new speakers and multiple submissions per person.
 122 | If you have any interest in {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()} – or something else you think matches our conference, please submit your proposal!
 123 | 
 124 | {disclaimer}
 125 | """
 126 |             event.cfp.deadline = event.datetime_from - dt.timedelta(days=60)
 127 |             event.cfp.save()
 128 |             event.settings.review_max_score = 2
 129 |             self.event = event
 130 |             self.build_room()
 131 |             self.build_room()
 132 |         return event
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 5 (Tổng nhánh C2: 10; N = 16, E = 19, V(G) = 6)

START → 1
1   L55–56: administrators = User.objects.filter(is_admi… … if not administrators:   đúng → 2   sai → 3
2   L57–62: self.stdout.write( … return None   → EXIT
3   L63–67: organiser, team = create_organiser_with_team( … case "cfp":   khớp → 4   không khớp → 5
4   L68: event_start = now() + dt.timedelta(days=35)   → 10
5   L69: case "review":   khớp → 6   không khớp → 7
6   L70: event_start = now() + dt.timedelta(days=25)   → 10
7   L71: case "over":   khớp → 8   không khớp → 9
8   L72: event_start = now() - dt.timedelta(days=10)   → 10
9   L73–74: case _: # end_stage == 'schedule' … event_start = now() - dt.timedelta(days=1)   → 10
10  L75–80: self.bs = self.fake.bs() … with scopes_disabled():
12  L104: event.save()   → 13
13  L106: for _ in range(self.fake.random_int(min=2, max=5)):   lặp → 14   thoát vòng lặp → 15
14  L107: Track.objects.create(   → 13
15  L112–132: state = "open" if end_stage == "cfp" else "c… … return event   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L56→L57 (Đúng)
  2. L56→L63 (Sai)
  3. L67→L68 (khớp)
  4. L67→L69 (không khớp)
  5. L69→L70 (khớp)
  6. L69→L71 (không khớp)
  7. L71→L72 (khớp)
  8. L71→L73 (không khớp)
  9. L106→L107 (lặp)
  10. L106→L112 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.management.commands.create_test_event`
- Chữ ký gọi: `def build_event(self, end_stage, slug)`
- Phương thức của lớp `Command`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.create_test_event import Command; Command.build_event(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): create_organiser_with_team, create_event | truy cập CSDL qua ORM/transaction (thay bằng stub): User.objects.filter, SubmissionType.objects.create, Track.objects.create | phương thức/thuộc tính của self/cls (đối tượng giả): self.fake.bs, self.fake.catch_phrase, self.stdout.write, self.build_room, self.style.ERROR, self.catch_phrase.lower, … (+5)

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
| `V2-052-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
