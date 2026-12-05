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
- Mã unit: `V2-014`
- Tên unit: `RequestRequire.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/cfp/forms.py`, dòng `103`–`158`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 103 |     def __init__(self, *args, **kwargs):
 104 |         super().__init__(*args, **kwargs)
 105 |         count_in = self.event.cfp.settings["count_length_in"]
 106 |         for key in self.Meta.request_require:
 107 |             visibility = self.event.cfp.fields.get(key, default_fields()[key])[
 108 |                 "visibility"
 109 |             ]
 110 |             if visibility == "do_not_ask":
 111 |                 self.fields.pop(key, None)
 112 |             elif field := self.fields.get(key):
 113 |                 field.required = visibility == "required"
 114 |                 field.widget.is_required = field.required
 115 |                 min_value = self.event.cfp.fields.get(key, {}).get("min_length")
 116 |                 max_value = self.event.cfp.fields.get(key, {}).get("max_length")
 117 |                 if min_value or max_value:
 118 |                     if min_value:
 119 |                         field.widget.attrs["data-minlength"] = min_value
 120 |                     if max_value:
 121 |                         field.widget.attrs["data-maxlength"] = max_value
 122 |                     field.widget.attrs["data-count-in"] = count_in
 123 |                     field.validators.append(
 124 |                         partial(
 125 |                             self.validate_field_length,
 126 |                             min_length=min_value,
 127 |                             max_length=max_value,
 128 |                             count_in=count_in,
 129 |                         )
 130 |                     )
 131 |                     field.original_help_text = getattr(field, "original_help_text", "")
 132 |                     field.added_help_text = self.get_help_text(
 133 |                         "", min_value, max_value, count_in
 134 |                     )
 135 |                     field.help_text = (
 136 |                         field.original_help_text + " " + field.added_help_text
 137 |                     )
 138 |         if field := self.fields.get("tags"):
 139 |             min_number, max_number = self.event.cfp.tag_limits
 140 |             field.original_help_text = getattr(
 141 |                 field, "original_help_text", field.help_text or ""
 142 |             )
 143 |             if min_number or max_number:
 144 |                 field.validators.append(
 145 |                     partial(
 146 |                         self.validate_tag_count,
 147 |                         min_number=min_number,
 148 |                         max_number=max_number,
 149 |                     )
 150 |                 )
 151 |                 field.added_help_text = self.get_tag_help_text(
 152 |                     "", min_number, max_number
 153 |                 )
 154 |                 field.help_text = (
 155 |                     field.original_help_text + " " + field.added_help_text
 156 |                 ).strip()
 157 |             elif field.original_help_text:
 158 |                 field.help_text = field.original_help_text
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 18, E = 26, V(G) = 10)

START → 1
1   L104–105: super().__init__(*args, **kwargs) … count_in = self.event.cfp.settings["count_le…   → 2
2   L106: for key in self.Meta.request_require:   thoát vòng lặp → 12   lặp → 3
3   L107–110: visibility = self.event.cfp.fields.get(key, … … if visibility == "do_not_ask":   đúng → 4   sai → 5
4   L111: self.fields.pop(key, None)   → 2
5   L112: elif field := self.fields.get(key):   sai → 2   đúng → 6
6   L113–117: field.required = visibility == "required" … if min_value or max_value:   sai → 2   đúng → 7
7   L118: if min_value:   đúng → 8   sai → 9
8   L119: field.widget.attrs["data-minlength"] = min_value   → 9
9   L120: if max_value:   đúng → 10   sai → 11
10  L121: field.widget.attrs["data-maxlength"] = max_value   → 11
11  L122–135: field.widget.attrs["data-count-in"] = count_… … field.help_text = (   → 2
12  L138: if field := self.fields.get("tags"):   đúng → 13   sai → EXIT
13  L139–143: min_number, max_number = self.event.cfp.tag_… … if min_number or max_number:   đúng → 14   sai → 15
14  L144–154: field.validators.append( … field.help_text = (   → EXIT
15  L157: elif field.original_help_text:   đúng → 16   sai → EXIT
16  L158: field.help_text = field.original_help_text   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L106→L107 (lặp)
  2. L106→L138 (thoát vòng lặp)
  3. L110→L111 (Đúng)
  4. L110→L112 (Sai)
  5. L112→L106 (Sai)
  6. L112→L113 (Đúng)
  7. L117→L106 (Sai)
  8. L117→L118 (Đúng)
  9. L118→L119 (Đúng)
  10. L118→L120 (Sai)
  11. L120→L121 (Đúng)
  12. L120→L122 (Sai)
  13. L138→L139 (Đúng)
  14. L138→thoát hàm (Sai)
  15. L143→L144 (Đúng)
  16. L143→L157 (Sai)
  17. L157→L158 (Đúng)
  18. L157→thoát hàm (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_014_RequestRequire___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.cfp.forms`
- Chữ ký gọi: `def __init__(self, *args, **kwargs)`
- Phương thức của lớp `RequestRequire`
  - Hàm khởi tạo gốc: `def __init__(self, *args, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.cfp.forms import RequestRequire; RequestRequire.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): default_fields | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self.fields.get, self.event.cfp.fields.get, self.fields.pop, self.get_tag_help_text, self.event.cfp.fields.get(key, {}).get, self.get_help_text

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
| `V2-014-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_014_RequestRequire___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
