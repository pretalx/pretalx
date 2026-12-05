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
- Mã unit: `U016`
- Tên unit: `TablePreferencesForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/common/forms/tables.py`, dòng `25`–`90`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  25 |     def __init__(
  26 |         self, *args, table=None, export=False, selected=None, ordering=None, **kwargs
  27 |     ):
  28 |         if not table:
  29 |             raise ValueError("No table provided to TablePreferencesForm")
  30 | 
  31 |         super().__init__(*args, **kwargs)
  32 | 
  33 |         self.table = table
  34 |         self.export = export
  35 |         self.shown_columns = []
  36 |         self.hidden_columns = []
  37 |         self.sort_choices = []
  38 |         numeric = {}
  39 | 
  40 |         canonical = {
  41 |             name: order for order, name in enumerate(table.canonical_column_names)
  42 |         }
  43 | 
  44 |         for name, column in table.columns.items():
  45 |             if not self._is_configurable(name, column):
  46 |                 continue
  47 |             entry = {
  48 |                 "name": name,
  49 |                 "label": str(column.verbose_name),
  50 |                 "order": canonical[name],
  51 |             }
  52 |             shown = name in selected if selected is not None else column.visible
  53 |             if shown:
  54 |                 self.shown_columns.append(entry)
  55 |             else:
  56 |                 self.hidden_columns.append(entry)
  57 |             if column.orderable:
  58 |                 numeric[name] = is_numeric_column(column)
  59 |                 self.sort_choices.append({**entry, "numeric": numeric[name]})
  60 | 
  61 |         if selected is not None:
  62 |             position = {name: index for index, name in enumerate(selected)}
  63 |             self.shown_columns.sort(key=lambda column: position[column["name"]])
  64 |         self.hidden_columns.sort(key=lambda column: column["order"])
  65 |         self.sort_choices.sort(key=lambda choice: choice["label"])
  66 |         if ordering is None:
  67 |             levels = table.current_ordering
  68 |         else:
  69 |             levels = [
  70 |                 {
  71 |                     "column": field.removeprefix("-"),
  72 |                     "direction": "desc" if field.startswith("-") else "asc",
  73 |                 }
  74 |                 for field in ordering
  75 |             ]
  76 |         self.sort_levels = [
  77 |             {**level, "numeric": numeric[level["column"]]}
  78 |             for level in levels
  79 |             if level["column"] in numeric
  80 |         ][:MAX_SORT_LEVELS]
  81 | 
  82 |         known = {
  83 |             column["name"] for column in (*self.shown_columns, *self.hidden_columns)
  84 |         }
  85 |         defaults = (
  86 |             getattr(table, "default_columns", None)
  87 |             or getattr(getattr(table, "Meta", None), "fields", None)
  88 |             or [column["name"] for column in self.shown_columns]
  89 |         )
  90 |         self.default_columns = [name for name in defaults if name in known]
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 19, E = 25, V(G) = 8)

START → 1
1   L28: if not table:   đúng → 2   sai → 3
2   L29: raise ValueError("No table provided to TablePreferencesForm")   → EXIT
3   L31–40: super().__init__(*args, **kwargs) … canonical = {   → 4
4   L44: for name, column in table.columns.items():   thoát vòng lặp → 12   lặp → 5
5   L45: if not self._is_configurable(name, column):   đúng → 6   sai → 7
6   L46: continue   → 4
7   L47–53: entry = { … if shown:   đúng → 8   sai → 9
8   L54: self.shown_columns.append(entry)   → 10
9   L56: self.hidden_columns.append(entry)   → 10
10  L57: if column.orderable:   đúng → 11   sai → 4
11  L58–59: numeric[name] = is_numeric_column(column) … self.sort_choices.append({**entry, "numeric"…   → 4
12  L61: if selected is not None:   đúng → 13   sai → 14
13  L62–63: position = {name: index for index, name in e… … self.shown_columns.sort(key=lambda column: p…   → 14
14  L64–66: self.hidden_columns.sort(key=lambda column: … … if ordering is None:   đúng → 15   sai → 16
15  L67: levels = table.current_ordering   → 17
16  L69: levels = [   → 17
17  L76–90: self.sort_levels = [ … self.default_columns = [name for name in def…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L28→L29 (Đúng)
  2. L28→L31 (Sai)
  3. L44→L45 (lặp)
  4. L44→L61 (thoát vòng lặp)
  5. L45→L46 (Đúng)
  6. L45→L47 (Sai)
  7. L53→L54 (Đúng)
  8. L53→L56 (Sai)
  9. L57→L44 (Sai)
  10. L57→L58 (Đúng)
  11. L61→L62 (Đúng)
  12. L61→L64 (Sai)
  13. L66→L67 (Đúng)
  14. L66→L69 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.forms.tables`
- Chữ ký gọi: `def __init__(self, *args, table=None, export=False, selected=None, ordering=None, **kwargs)`
- Phương thức của lớp `TablePreferencesForm`
  - Hàm khởi tạo gốc: `def __init__(self, *args, table=None, export=False, selected=None, ordering=None, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation)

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
| `U016-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
