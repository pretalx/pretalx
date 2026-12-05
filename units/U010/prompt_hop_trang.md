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
- Mã unit: `U010`
- Tên unit: `change_row`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/templatetags/history.py`, dòng `64`–`141`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  63 | @register.inclusion_tag("common/change_row.html", takes_context=True)
  64 | def change_row(context, field, change, log):
  65 |     from pretalx.common.text.diff import preformat_diff, render_diff  # noqa: PLC0415 -- slow import
  66 | 
  67 |     event = context.get("request").event
  68 |     locale = event.locale if event else get_language()
  69 |     question = change.get("question")
  70 |     old_value = change.get("old")
  71 |     new_value = change.get("new")
  72 |     field_obj = change.get("field")
  73 |     form_field = change.get("form_field")
  74 |     label = question.question if question else change.get("label")
  75 |     if not label:
  76 |         label = field
  77 |     if not question:
  78 |         label = capfirst(label)
  79 | 
  80 |     result = {
  81 |         "label": label,
  82 |         "old": old_value,
  83 |         "new": new_value,
  84 |         "question": change.get("question"),
  85 |     }
  86 | 
  87 |     if "old_display" in change or "new_display" in change:
  88 |         result["old"] = change.get("old_display", old_value)
  89 |         result["new"] = change.get("new_display", new_value)
  90 |     elif (field_obj and isinstance(field_obj, models.BooleanField)) or isinstance(
  91 |         form_field, forms.BooleanField
  92 |     ):
  93 |         result["old"] = render_boolean(old_value)
  94 |         result["new"] = render_boolean(new_value)
  95 |     elif choices := (change.get("choices") or form_field_choices(form_field)):
  96 |         result["old"] = resolve_choices(choices, old_value)
  97 |         result["new"] = resolve_choices(choices, new_value)
  98 |     elif isinstance(old_value, (list, tuple)) or isinstance(new_value, (list, tuple)):
  99 |         result["old"] = render_list(old_value)
 100 |         result["new"] = render_list(new_value)
 101 |     elif getattr(log.content_object, f"get_{field}_display", None):
 102 |         result["old"] = get_display(log.content_object, field, old_value)
 103 |         result["new"] = get_display(log.content_object, field, new_value)
 104 |     elif isinstance(old_value, dict) or isinstance(new_value, dict):
 105 |         if not isinstance(old_value, dict):
 106 |             lang = next(iter(new_value)) if len(new_value) == 1 else locale
 107 |             old_value = {lang: old_value or ""}
 108 |         if not isinstance(new_value, dict):
 109 |             lang = next(iter(old_value)) if len(old_value) == 1 else locale
 110 |             new_value = {lang: new_value or ""}
 111 | 
 112 |         languages = set(old_value.keys()) | set(new_value.keys())
 113 |         rows = []
 114 |         for lang in languages:
 115 |             lang_old = old_value.get(lang)
 116 |             lang_new = new_value.get(lang)
 117 |             diff_data = render_diff(lang_old, lang_new)
 118 |             rows.append(
 119 |                 {
 120 |                     "label": None,
 121 |                     "old": lang_old,
 122 |                     "new": lang_new,
 123 |                     "language": lang,
 124 |                     "question": change.get("question"),
 125 |                     "diff_data": diff_data,
 126 |                 }
 127 |             )
 128 |         rows[0]["label"] = label
 129 |         rows[0]["rowspan"] = len(languages)
 130 |         return {"rows": rows, "field": field}
 131 |     else:
 132 |         result["preformatted"] = isinstance(field_obj, models.FileField)
 133 |         result["diff_data"] = render_diff(
 134 |             old_value, new_value, markdown=not result["preformatted"]
 135 |         )
 136 |         if result["preformatted"]:
 137 |             result["diff_data"] = preformat_diff(
 138 |                 result["diff_data"], old_value, new_value
 139 |             )
 140 | 
 141 |     return {"rows": [result], "field": field}
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 12 (Tổng nhánh C2: 24; N = 29, E = 39, V(G) = 13)

START → 1
1   L65: from pretalx.common.text.diff import preformat_diff, render_diff # noqa: PLC0415 -- slo…
2   L67–75: event = context.get("request").event … if not label:   đúng → 3   sai → 4
3   L76: label = field   → 4
4   L77: if not question:   đúng → 5   sai → 6
5   L78: label = capfirst(label)   → 6
6   L80–87: result = { … if "old_display" in change or "new_display" …   đúng → 7   sai → 8
7   L88–89: result["old"] = change.get("old_display", ol… … result["new"] = change.get("new_display", ne…   → 27
8   L90: elif (field_obj and isinstance(field_obj, models.BooleanField)) or isinstance(   sai → 10   đúng → 9
9   L93–94: result["old"] = render_boolean(old_value) … result["new"] = render_boolean(new_value)   → 27
10  L95: elif choices := (change.get("choices") or form_field_choices(form_field)):   đúng → 11   sai → 12
11  L96–97: result["old"] = resolve_choices(choices, old… … result["new"] = resolve_choices(choices, new…   → 27
12  L98: elif isinstance(old_value, (list, tuple)) or isinstance(new_value, (list, tuple)):   đúng → 13   sai → 14
13  L99–100: result["old"] = render_list(old_value) … result["new"] = render_list(new_value)   → 27
14  L101: elif getattr(log.content_object, f"get_{field}_display", None):   đúng → 15   sai → 16
15  L102–103: result["old"] = get_display(log.content_obje… … result["new"] = get_display(log.content_obje…   → 27
16  L104: elif isinstance(old_value, dict) or isinstance(new_value, dict):   đúng → 17   sai → 25
17  L105: if not isinstance(old_value, dict):   đúng → 18   sai → 19
18  L106–107: lang = next(iter(new_value)) if len(new_valu… … old_value = {lang: old_value or ""}   → 19
19  L108: if not isinstance(new_value, dict):   đúng → 20   sai → 21
20  L109–110: lang = next(iter(old_value)) if len(old_valu… … new_value = {lang: new_value or ""}   → 21
21  L112–113: languages = set(old_value.keys()) | set(new_… … rows = []   → 22
22  L114: for lang in languages:   lặp → 23   thoát vòng lặp → 24
23  L115–118: lang_old = old_value.get(lang) … rows.append(   → 22
24  L128–130: rows[0]["label"] = label … return {"rows": rows, "field": field}   → EXIT
25  L132–136: result["preformatted"] = isinstance(field_ob… … if result["preformatted"]:   đúng → 26   sai → 27
26  L137: result["diff_data"] = preformat_diff(   → 27
27  L141: return {"rows": [result], "field": field}   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L75→L76 (Đúng)
  2. L75→L77 (Sai)
  3. L77→L78 (Đúng)
  4. L77→L80 (Sai)
  5. L87→L88 (Đúng)
  6. L87→L90 (Sai)
  7. L90→L93 (Đúng)
  8. L90→L95 (Sai)
  9. L95→L96 (Đúng)
  10. L95→L98 (Sai)
  11. L98→L101 (Sai)
  12. L98→L99 (Đúng)
  13. L101→L102 (Đúng)
  14. L101→L104 (Sai)
  15. L104→L105 (Đúng)
  16. L104→L132 (Sai)
  17. L105→L106 (Đúng)
  18. L105→L108 (Sai)
  19. L108→L109 (Đúng)
  20. L108→L112 (Sai)
  21. L114→L115 (lặp)
  22. L114→L128 (thoát vòng lặp)
  23. L136→L137 (Đúng)
  24. L136→L141 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U010_change_row.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.templatetags.history`
- Chữ ký gọi: `def change_row(context, field, change, log)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U010-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U010_change_row.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
