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
- Mã unit: `U023`
- Tên unit: `XLSXSerializer.render`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/export.py`, dòng `249`–`331`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 249 |     def render(self, table, file):
 250 |         workbook = xlsxwriter.Workbook(
 251 |             file,
 252 |             {
 253 |                 "constant_memory": True,
 254 |                 "default_format_properties": {
 255 |                     "font_name": "Calibri",  # library default
 256 |                     "font_size": 11,  # library default
 257 |                     "valign": "top",
 258 |                 },
 259 |                 "nan_inf_to_errors": True,
 260 |                 "remove_timezone": True,
 261 |             },
 262 |         )
 263 |         workbook.set_properties(
 264 |             {"title": str(table.export_name or ""), "author": "pretalx"}
 265 |         )
 266 |         worksheet = workbook.add_worksheet(self.sheet_name(table.export_name))
 267 |         worksheet.freeze_panes(1, 0)
 268 |         worksheet.ignore_errors({"number_stored_as_text": "A1:XFD1048576"})
 269 |         worksheet.repeat_rows(0)
 270 |         worksheet.set_landscape()
 271 |         worksheet.fit_to_pages(1, 0)
 272 |         bold = workbook.add_format({"bold": True})
 273 |         wrap = workbook.add_format({"text_wrap": True})
 274 |         checkbox = workbook.add_format(
 275 |             {"checkbox": True}
 276 |         )  # pre-2024 versions show as TRUE / FALSE
 277 |         date_formats = (
 278 |             (
 279 |                 dt.datetime,
 280 |                 workbook.add_format({"num_format": "yyyy-mm-dd hh:mm"}),
 281 |                 "%Y-%m-%d %H:%M",
 282 |             ),
 283 |             (dt.date, workbook.add_format({"num_format": "yyyy-mm-dd"}), "%Y-%m-%d"),
 284 |             (dt.time, workbook.add_format({"num_format": "hh:mm"}), "%H:%M"),
 285 |         )
 286 | 
 287 |         rows = table.as_values()
 288 |         headers = [str(header) for header in next(rows)]
 289 |         # autofit() does not work in constant_memory mode, so we track width while writing.
 290 |         # We add 16 pixels for the filter button, like xlsxwriter does.
 291 |         widths = {
 292 |             col: self.text_width(header) + 16 for col, header in enumerate(headers)
 293 |         }
 294 |         for col, header in enumerate(headers):
 295 |             worksheet.write_string(0, col, header, bold)
 296 |         last_row = 0
 297 |         for last_row, row in enumerate(rows, start=1):
 298 |             for col, raw in enumerate(row):
 299 |                 value = self.format_value(raw)
 300 |                 if value is None:
 301 |                     continue
 302 |                 if isinstance(value, str):
 303 |                     if not re.fullmatch(
 304 |                         r"https?://\S+", value, re.IGNORECASE
 305 |                     ) or worksheet.write_url(last_row, col, value):
 306 |                         # write_url can fail for absurdly long links or too many in one sheet (65530)
 307 |                         worksheet.write_string(
 308 |                             last_row, col, value, wrap if "\n" in value else None
 309 |                         )
 310 |                     text = value
 311 |                 elif isinstance(value, bool):
 312 |                     worksheet.write_boolean(last_row, col, value, checkbox)
 313 |                     text = "TRUE" if value else "FALSE"
 314 |                 elif isinstance(value, (dt.date, dt.time)):
 315 |                     cell_format, pattern = next(
 316 |                         (cell_format, pattern)
 317 |                         for value_type, cell_format, pattern in date_formats
 318 |                         if isinstance(value, value_type)
 319 |                     )
 320 |                     worksheet.write_datetime(last_row, col, value, cell_format)
 321 |                     text = value.strftime(pattern)
 322 |                 else:
 323 |                     worksheet.write_number(last_row, col, value)
 324 |                     text = str(value)
 325 |                 widths[col] = max(widths[col], self.text_width(text))
 326 |         worksheet.autofilter(0, 0, last_row, len(headers) - 1)
 327 |         for col, width in widths.items():
 328 |             # 64 is the default column width. Capping at 500 to keep the table sane.
 329 |             if width > 64:
 330 |                 worksheet.set_column_pixels(col, col, min(width, 500))
 331 |         workbook.close()
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 10 (Tổng nhánh C2: 20; N = 25, E = 34, V(G) = 11)

START → 1
1   L250–291: workbook = xlsxwriter.Workbook( … widths = {   → 2
2   L294: for col, header in enumerate(headers):   lặp → 3   thoát vòng lặp → 4
3   L295: worksheet.write_string(0, col, header, bold)   → 2
4   L296: last_row = 0   → 5
5   L297: for last_row, row in enumerate(rows, start=1):   thoát vòng lặp → 19   lặp → 6
6   L298: for col, raw in enumerate(row):   thoát vòng lặp → 5   lặp → 7
7   L299–300: value = self.format_value(raw) … if value is None:   đúng → 8   sai → 9
8   L301: continue   → 6
9   L302: if isinstance(value, str):   đúng → 10   sai → 13
10  L303: if not re.fullmatch(   đúng → 11   sai → 12
11  L307: worksheet.write_string(   → 12
12  L310: text = value   → 18
13  L311: elif isinstance(value, bool):   đúng → 14   sai → 15
14  L312–313: worksheet.write_boolean(last_row, col, value… … text = "TRUE" if value else "FALSE"   → 18
15  L314: elif isinstance(value, (dt.date, dt.time)):   đúng → 16   sai → 17
16  L315–321: cell_format, pattern = next( … text = value.strftime(pattern)   → 18
17  L323–324: worksheet.write_number(last_row, col, value) … text = str(value)   → 18
18  L325: widths[col] = max(widths[col], self.text_width(text))   → 6
19  L326: worksheet.autofilter(0, 0, last_row, len(headers) - 1)   → 20
20  L327: for col, width in widths.items():   lặp → 21   thoát vòng lặp → 23
21  L329: if width > 64:   sai → 20   đúng → 22
22  L330: worksheet.set_column_pixels(col, col, min(width, 500))   → 20
23  L331: workbook.close()   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L294→L295 (lặp)
  2. L294→L296 (thoát vòng lặp)
  3. L297→L298 (lặp)
  4. L297→L326 (thoát vòng lặp)
  5. L298→L297 (thoát vòng lặp)
  6. L298→L299 (lặp)
  7. L300→L301 (Đúng)
  8. L300→L302 (Sai)
  9. L302→L303 (Đúng)
  10. L302→L311 (Sai)
  11. L303→L307 (Đúng)
  12. L303→L310 (Sai)
  13. L311→L312 (Đúng)
  14. L311→L314 (Sai)
  15. L314→L315 (Đúng)
  16. L314→L323 (Sai)
  17. L327→L329 (lặp)
  18. L327→L331 (thoát vòng lặp)
  19. L329→L327 (Sai)
  20. L329→L330 (Đúng)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U023_XLSXSerializer_render.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.tables.export`
- Chữ ký gọi: `def render(self, table, file)`
- Phương thức của lớp `XLSXSerializer`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time)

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
| `U023-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U023_XLSXSerializer_render.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
