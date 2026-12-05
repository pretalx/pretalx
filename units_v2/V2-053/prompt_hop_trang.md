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
- Mã unit: `V2-053`
- Tên unit: `Command.handle`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/init.py`, dòng `56`–`128`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  55 |     @transaction.atomic
  56 |     def handle(self, *args, **options):
  57 |         self.stdout.write(
  58 |             self.style.SUCCESS(
  59 |                 "\nWelcome to pretalx! This is my initialization command, please use it only once."
  60 |             )
  61 |         )
  62 | 
  63 |         if options["interactive"]:
  64 |             self.stdout.write(
  65 |                 "You can abort this command at any time using C-c, and it will save no data."
  66 |             )
  67 |         else:
  68 |             required_env_vars = (
  69 |                 "DJANGO_SUPERUSER_EMAIL",
  70 |                 "DJANGO_SUPERUSER_EMAIL",
  71 |                 organiser_name_env,
  72 |                 organiser_slug_env,
  73 |             )
  74 |             for env_var in required_env_vars:
  75 |                 if not environ.get(env_var):
  76 |                     self.stdout.write(
  77 |                         self.style.ERROR(
  78 |                             f"You must provide the environment variable {env_var} "
  79 |                             "if you run this command in non-interactive mode.\n"
  80 |                             "Please refer to the documentation: https://docs.pretalx.org/administrator/commands/#init"
  81 |                         )
  82 |                     )
  83 |                     sys.exit(-1)
  84 | 
  85 |         self.stdout.write(
  86 |             "\nLet's get you a user with the right to create new events and access every event on this pretalx instance."
  87 |         )
  88 |         call_command("createsuperuser", interactive=options["interactive"])
  89 | 
  90 |         user = User.objects.order_by("-id").filter(is_administrator=True).first()
  91 | 
  92 |         self.stdout.write(
  93 |             "\nLet's also create a first organiser: This will allow you to invite further people and create events."
  94 |         )
  95 |         self.stdout.write("\n")
  96 | 
  97 |         organiser_name = self.get_nonempty(
  98 |             f'Name (e.g. "{organiser_name_default}"): ',
  99 |             organiser_name_env if not options["interactive"] else None,
 100 |         )
 101 |         while True:
 102 |             organiser_slug = self.get_nonempty(
 103 |                 f'Slug (e.g. "{organiser_slug_default}", used in urls): ',
 104 |                 organiser_slug_env if not options["interactive"] else None,
 105 |             )
 106 |             try:
 107 |                 organiser, team = create_organiser_with_team(
 108 |                     name=organiser_name, slug=organiser_slug, users=[user]
 109 |                 )
 110 |             except ValidationError as error:
 111 |                 for message in error.messages:
 112 |                     self.stdout.write(self.style.ERROR(f"  {message}"))
 113 |                 if not options["interactive"]:
 114 |                     sys.exit(-1)
 115 |                 continue
 116 |             break
 117 | 
 118 |         event_url = urljoin(settings.SITE_URL, reverse("orga:event.create"))
 119 |         team_url = urljoin(
 120 |             settings.SITE_URL,
 121 |             reverse(
 122 |                 "orga:organiser.teams.update",
 123 |                 kwargs={"organiser": organiser.slug, "pk": team.pk},
 124 |             ),
 125 |         )
 126 |         self.stdout.write(self.style.SUCCESS("\nNow that this is done, you can:"))
 127 |         self.stdout.write(f" - Create your first event at {event_url}")
 128 |         self.stdout.write(f" - Invite somebody to the organiser team at {team_url}")
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 5 (Tổng nhánh C2: 10; N = 16, E = 20, V(G) = 6)

START → 1
1   L57–63: self.stdout.write( … if options["interactive"]:   đúng → 2   sai → 3
2   L64: self.stdout.write(   → 7
3   L68: required_env_vars = (   → 4
4   L74: for env_var in required_env_vars:   lặp → 5   thoát vòng lặp → 7
5   L75: if not environ.get(env_var):   sai → 4   đúng → 6
6   L76–83: self.stdout.write( … sys.exit(-1)   → 4
7   L85–97: self.stdout.write( … organiser_name = self.get_nonempty(   → 8
8   L101–128: while True: … self.stdout.write(f" - Invite somebody to th…   → EXIT
9   L110: except ValidationError as error:   → 10
10  L111: for message in error.messages:   lặp → 11   thoát vòng lặp → 12
11  L112: self.stdout.write(self.style.ERROR(f" {message}"))   → 10
12  L113: if not options["interactive"]:   đúng → 13   sai → 14
13  L114: sys.exit(-1)   → 14
14  L115: continue   → 8

Danh sách nhánh C2 cần phủ:
  1. L63→L64 (Đúng)
  2. L63→L68 (Sai)
  3. L74→L75 (lặp)
  4. L74→L85 (thoát vòng lặp)
  5. L75→L74 (Sai)
  6. L75→L76 (Đúng)
  7. L111→L112 (lặp)
  8. L111→L113 (thoát vòng lặp)
  9. L113→L114 (Đúng)
  10. L113→L115 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_053_Command_handle.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.management.commands.init`
- Chữ ký gọi: `def handle(self, *args, **options)`
- Phương thức của lớp `Command`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.init import Command; Command.handle(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): create_organiser_with_team | truy cập CSDL qua ORM/transaction (thay bằng stub): User.objects.order_by('-id').filter(is_administrator=True).…, User.objects.order_by('-id').filter, User.objects.order_by, @transaction.atomic | phương thức/thuộc tính của self/cls (đối tượng giả): self.stdout.write, self.get_nonempty, self.style.SUCCESS, self.style.ERROR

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
| `V2-053-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_053_Command_handle.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
