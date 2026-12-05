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
- Mã unit: `V2-009`
- Tên unit: `Command.handle`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/shell.py`, dòng `59`–`141`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  59 |     def handle(self, *args, **options):
  60 |         if self.is_non_interactive(options):
  61 |             options["verbosity"] = 0
  62 | 
  63 |         if options.pop("print_sql", None):
  64 |             connection.force_debug_cursor = True
  65 |             logger = logging.getLogger("django.db.backends")
  66 |             logger.setLevel(logging.DEBUG)
  67 |             # Further configuration for logger handler can be added here if needed
  68 |             # For example, to ensure output goes to stdout/stderr:
  69 |             if not logger.handlers:
  70 |                 handler = logging.StreamHandler()
  71 |                 logger.addHandler(handler)
  72 | 
  73 |         if options.pop("unsafe_disable_scopes", None):
  74 |             with scopes_disabled():
  75 |                 return super().handle(*args, **options)
  76 | 
  77 |         event_slug_str = options.pop("event", None)
  78 |         if not event_slug_str:
  79 |             self.stdout.write(
  80 |                 self.style.ERROR(
  81 |                     "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"
  82 |                 )
  83 |             )
  84 |             sys.exit(-1)
  85 | 
  86 |         event = Event.objects.filter(slug__iexact=event_slug_str.strip()).first()
  87 |         if not event:
  88 |             self.stdout.write(self.style.ERROR("Event not found!"))
  89 |             sys.exit(-1)
  90 |         self.scoped_event = event
  91 | 
  92 |         if (
  93 |             options["no_startup"]
  94 |             or os.environ.get("PYTHONSTARTUP")
  95 |             or self.is_non_interactive(options)
  96 |         ):
  97 |             # The user wants to skip startup execution or has their own startup file,
  98 |             # or we aren’t opening an interactive shell at all.
  99 |             with scope(event=event):
 100 |                 return super().handle(*args, **options)
 101 | 
 102 |         # We’re setting the local event variable to the scoped event in a namedtempfile
 103 |         # and are setting that to os.environ
 104 |         runline = f"event = Event.objects.get(slug='{event.slug}')"
 105 |         startup_file_name = None
 106 | 
 107 |         try:
 108 |             with tempfile.NamedTemporaryFile(
 109 |                 mode="w+", suffix=".py", delete=False
 110 |             ) as f:
 111 |                 startup_file_name = f.name
 112 |                 f.write(runline)
 113 |             os.environ["PYTHONSTARTUP"] = startup_file_name
 114 |             use_ipython_style = False
 115 |             interface = options.get("interface")
 116 |             if interface not in ("bpython", "python"):
 117 |                 with suppress(ImportError):
 118 |                     import IPython  # noqa: F401, PLC0415 -- optional dependency
 119 | 
 120 |                     use_ipython_style = True
 121 | 
 122 |             if use_ipython_style:
 123 |                 self.stdout.write(self.style.SUCCESS("In [0]: ") + "event")
 124 |                 self.stdout.write(self.style.ERROR("Out[0]: ") + repr(event))
 125 |             else:
 126 |                 self.stdout.write(self.style.SUCCESS(">>> event"))
 127 |                 self.stdout.write(self.style.SUCCESS(repr(event)))
 128 |             self.stdout.write()
 129 | 
 130 |             with scope(event=event):
 131 |                 return super().handle(*args, **options)
 132 |         finally:
 133 |             if (
 134 |                 "PYTHONSTARTUP" in os.environ
 135 |             ):  # pragma: no branch -- only untaken on tempfile creation failure
 136 |                 del os.environ["PYTHONSTARTUP"]
 137 | 
 138 |             if startup_file_name:
 139 |                 startup_file = Path(startup_file_name)
 140 |                 if startup_file.exists():
 141 |                     startup_file.unlink()
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 25, E = 32, V(G) = 11)

START → 1
1   L60: if self.is_non_interactive(options):   đúng → 2   sai → 3
2   L61: options["verbosity"] = 0   → 3
3   L63: if options.pop("print_sql", None):   đúng → 4   sai → 6
4   L64–69: connection.force_debug_cursor = True … if not logger.handlers:   đúng → 5   sai → 6
5   L70–71: handler = logging.StreamHandler() … logger.addHandler(handler)   → 6
6   L73: if options.pop("unsafe_disable_scopes", None):   đúng → 7   sai → 8
7   L74–75: with scopes_disabled(): … return super().handle(*args, **options)   → EXIT
8   L77–78: event_slug_str = options.pop("event", None) … if not event_slug_str:   sai → 10   đúng → 9
9   L79–84: self.stdout.write( … sys.exit(-1)   → 10
10  L86–87: event = Event.objects.filter(slug__iexact=ev… … if not event:   đúng → 11   sai → 12
11  L88–89: self.stdout.write(self.style.ERROR("Event no… … sys.exit(-1)   → 12
12  L90–92: self.scoped_event = event … if (   đúng → 13   sai → 14
13  L99–100: with scope(event=event): … return super().handle(*args, **options)   → EXIT
14  L104–116: runline = f"event = Event.objects.get(slug='… … if interface not in ("bpython", "python"):   đúng → 15   sai → 17
15  L117: with suppress(ImportError):
16  L120: use_ipython_style = True   → 17
17  L122: if use_ipython_style:   đúng → 18   sai → 19
18  L123–124: self.stdout.write(self.style.SUCCESS("In [0]… … self.stdout.write(self.style.ERROR("Out[0]: …   → 20
19  L126–127: self.stdout.write(self.style.SUCCESS(">>> ev… … self.stdout.write(self.style.SUCCESS(repr(ev…   → 20
20  L128–131: self.stdout.write() … return super().handle(*args, **options)   → EXIT
21  L133: if (   nhánh → 22   nhánh → 23
22  L136: del os.environ["PYTHONSTARTUP"]   → 23
23  L138–141: if startup_file_name: … startup_file.unlink()

Danh sách nhánh C2 cần phủ:
  1. L60→L61 (Đúng)
  2. L60→L63 (Sai)
  3. L63→L64 (Đúng)
  4. L63→L73 (Sai)
  5. L69→L70 (Đúng)
  6. L69→L73 (Sai)
  7. L73→L74 (Đúng)
  8. L73→L77 (Sai)
  9. L78→L79 (Đúng)
  10. L78→L86 (Sai)
  11. L87→L88 (Đúng)
  12. L87→L90 (Sai)
  13. L92→L104 (Sai)
  14. L92→L99 (Đúng)
  15. L116→L117 (Đúng)
  16. L116→L122 (Sai)
  17. L122→L123 (Đúng)
  18. L122→L126 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_009_Command_handle.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.management.commands.shell`
- Chữ ký gọi: `def handle(self, *args, **options)`
- Phương thức của lớp `Command`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.shell import Command; Command.handle(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Event.objects.filter(slug__iexact=event_slug_str.strip()).f…, Event.objects.filter | phương thức lớp cha qua super() (thay bằng stub): super().handle | phương thức/thuộc tính của self/cls (đối tượng giả): self.is_non_interactive, self.stdout.write, self.style.ERROR, self.style.SUCCESS | gọi trên tham số đầu vào (driver truyền đối tượng giả): options.pop, options.get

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
| `V2-009-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_009_Command_handle.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
