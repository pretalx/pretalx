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
- Mã unit: `V2-059`
- Tên unit: `render_diff`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/text/diff.py`, dòng `88`–`155`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  88 | def render_diff(old_value, new_value, threshold=None, markdown=True):
  89 |     """
  90 |     Render a diff between old and new values.
  91 | 
  92 |     Returns:
  93 |         dict with:
  94 |         - is_diff: bool indicating if diff was applied
  95 |         - old: original old value (if not diff)
  96 |         - new: original new value (if not diff)
  97 |         - old_html: rendered HTML for old value (if diff)
  98 |         - new_html: rendered HTML for new value (if diff)
  99 |     """
 100 |     old_str = str(old_value) if old_value is not None else ""
 101 |     new_str = str(new_value) if new_value is not None else ""
 102 | 
 103 |     should_diff = (
 104 |         isinstance(old_value, (str, type(None)))
 105 |         and isinstance(new_value, (str, type(None)))
 106 |         and old_value
 107 |         and new_value
 108 |         and (not threshold or (len(old_str) >= threshold or len(new_str) >= threshold))
 109 |     )
 110 | 
 111 |     if not should_diff:
 112 |         result = {"is_diff": False}
 113 |         if not markdown:
 114 |             return result
 115 |         if detect_markdown(old_value):
 116 |             result["old_html"] = mark_safe(render_markdown(old_value))  # noqa: S308  -- render_markdown sanitises
 117 |         if detect_markdown(new_value):
 118 |             result["new_html"] = mark_safe(render_markdown(new_value))  # noqa: S308  -- render_markdown sanitises
 119 |         return result
 120 | 
 121 |     # Calculate word-level diff
 122 |     dmp = diff_match_patch()
 123 |     (old_chars, new_chars), token_array = _tokens_to_chars(old_str, new_str)
 124 |     diffs = dmp.diff_main(old_chars, new_chars, False)
 125 |     dmp.diff_cleanupSemantic(diffs)
 126 | 
 127 |     # Generate HTML for old and new versions
 128 |     old_html_parts = []
 129 |     new_html_parts = []
 130 |     old_line_start = new_line_start = True
 131 |     for op, chars in diffs:
 132 |         text = "".join(token_array[ord(char)] for char in chars)
 133 |         match op:
 134 |             case diff_match_patch.DIFF_DELETE:
 135 |                 old_html_parts.append(_render_change("del", text, old_line_start))
 136 |                 old_line_start = text.endswith("\n")
 137 |             case diff_match_patch.DIFF_INSERT:
 138 |                 new_html_parts.append(_render_change("ins", text, new_line_start))
 139 |                 new_line_start = text.endswith("\n")
 140 |             case _:
 141 |                 old_html_parts.append(escape(text))
 142 |                 new_html_parts.append(escape(text))
 143 |                 old_line_start = new_line_start = text.endswith("\n")
 144 | 
 145 |     old_html = "".join(old_html_parts)
 146 |     new_html = "".join(new_html_parts)
 147 |     if markdown and (detect_markdown(old_str) or detect_markdown(new_str)):
 148 |         old_html = render_markdown(old_html)
 149 |         new_html = render_markdown(new_html)
 150 | 
 151 |     return {
 152 |         "is_diff": True,
 153 |         "old_html": mark_safe(old_html),  # noqa: S308  -- built from escape() and render_markdown
 154 |         "new_html": mark_safe(new_html),  # noqa: S308  -- built from escape() and render_markdown
 155 |     }
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 5 (Tổng nhánh C2: 10; N = 14, E = 17, V(G) = 6)

START → 1
1   L100–111: old_str = str(old_value) if old_value is not… … if not should_diff:   đúng → 2   sai → 5
2   L112–113: result = {"is_diff": False} … if not markdown:   đúng → 3   sai → 4
3   L114: return result   → EXIT
4   L115–119: if detect_markdown(old_value): … return result   → EXIT
5   L122–130: dmp = diff_match_patch() … old_line_start = new_line_start = True   → 6
6   L131: for op, chars in diffs:   thoát vòng lặp → 12   lặp → 7
7   L132–134: text = "".join(token_array[ord(char)] for ch… … case diff_match_patch.DIFF_DELETE:   khớp → 8   không khớp → 9
8   L135–136: old_html_parts.append(_render_change("del", … … old_line_start = text.endswith("\n")   → 6
9   L137: case diff_match_patch.DIFF_INSERT:   khớp → 10   không khớp → 11
10  L138–139: new_html_parts.append(_render_change("ins", … … new_line_start = text.endswith("\n")   → 6
11  L140–143: case _: … old_line_start = new_line_start = text.endsw…   → 6
12  L145–149: old_html = "".join(old_html_parts) … new_html = render_markdown(new_html)

Danh sách nhánh C2 cần phủ:
  1. L111→L112 (Đúng)
  2. L111→L122 (Sai)
  3. L113→L114 (Đúng)
  4. L113→L115 (Sai)
  5. L131→L132 (lặp)
  6. L131→L145 (thoát vòng lặp)
  7. L134→L135 (khớp)
  8. L134→L137 (không khớp)
  9. L137→L138 (khớp)
  10. L137→L140 (không khớp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.text.diff`
- Chữ ký gọi: `def render_diff(old_value, new_value, threshold=None, markdown=True)`
- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB.
- Driver gọi trực tiếp: `from pretalx.common.text.diff import render_diff; render_diff(...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): render_markdown | hàm/lớp/biến cùng module (thay bằng stub): _tokens_to_chars, detect_markdown, _render_change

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
| `V2-059-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
