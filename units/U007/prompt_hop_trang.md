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
- Mã unit: `U007`
- Tên unit: `form_media`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/templatetags/form_media.py`, dòng `33`–`93`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  32 | @register.simple_tag(takes_context=True)
  33 | def form_media(
  34 |     context, always_base=False, extra_js=None, extra_css=None, table_media=False
  35 | ):
  36 |     # The entire point of this tag is to make sure that all form media is merged
  37 |     # and then only added once per template. If this tag has been invoked before,
  38 |     # it’s a noop.
  39 |     singleton_key = "__form_media_only_once"
  40 |     flat_context = context.flatten()
  41 |     if flat_context.get(singleton_key):
  42 |         return ""
  43 |     context[singleton_key] = True
  44 | 
  45 |     media = forms.Media()
  46 |     for name, item in context.flatten().items():
  47 |         if isinstance(item, forms.BaseFormSet):
  48 |             # with suppress(StopIteration):
  49 |             try:
  50 |                 first_form = next(iter(item))
  51 |                 media += first_form.media
  52 |             except StopIteration:
  53 |                 with suppress(Exception):
  54 |                     media += item.empty_form.media
  55 |             media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media
  56 |         elif isinstance(item, forms.BaseForm):
  57 |             media += item.media
  58 |         elif isinstance(item, forms.Media):
  59 |             media += item
  60 |         elif isinstance(item, (list, set)) and item:
  61 |             first_item = next(iter(item))
  62 |             if first_item and isinstance(first_item, forms.BaseForm):
  63 |                 if name == "extra_forms":
  64 |                     # This is the only current case of inherently different forms
  65 |                     # provided in a list, as these are the result of plugin hooks.
  66 |                     for subitem in item:
  67 |                         if isinstance(subitem, forms.BaseForm):
  68 |                             media += subitem.media
  69 |                 else:
  70 |                     # For all other form lists, let's assume that they are formset-like,
  71 |                     # and all require the same media files.
  72 |                     media += first_item.media
  73 |     if always_base or media._js or media._css:  # noqa: SLF001 -- Django Media internal
  74 |         media = DEFAULT_FORM_MEDIA + media
  75 |     if table_media:
  76 |         table = context.get("table")
  77 |         # Table-less filter bars (history, bulk review, mail compose) put the
  78 |         # filterset into the context directly.
  79 |         if context.get("filterset") or getattr(table, "filterset", None):
  80 |             media += FILTER_MEDIA
  81 |         if table:
  82 |             media += DEFAULT_TABLE_MEDIA
  83 |             if getattr(table, "configuration_form", None):
  84 |                 media += table.configuration_form.media
  85 |             if getattr(table, "exportable", False):
  86 |                 media += table.export_form.media + table.export_form.columns_form.media
  87 |     if extra_js:
  88 |         media += forms.Media(
  89 |             js=[forms.Script(js, defer="") for js in extra_js.split(",")]
  90 |         )
  91 |     if extra_css:
  92 |         media += forms.Media(css={"all": extra_css.split(",")})
  93 |     return media
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 16 (Tổng nhánh C2: 32; N = 33, E = 48, V(G) = 17)

START → 1
1   L39–41: singleton_key = "__form_media_only_once" … if flat_context.get(singleton_key):   đúng → 2   sai → 3
2   L42: return ""   → EXIT
3   L43–45: context[singleton_key] = True … media = forms.Media()   → 4
4   L46–47: for name, item in context.flatten().items(): … if isinstance(item, forms.BaseFormSet):   đúng → 5   sai → 8
5   L49–51: try: … media += first_form.media   → 7
6   L52–54: except StopIteration: … media += item.empty_form.media   → 7
7   L55: media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media   → 4
8   L56: elif isinstance(item, forms.BaseForm):   sai → 10   đúng → 9
9   L57: media += item.media   → 4
10  L58: elif isinstance(item, forms.Media):   đúng → 11   sai → 12
11  L59: media += item   → 4
12  L60: elif isinstance(item, (list, set)) and item:   đúng → 13   sai → 4
13  L61–62: first_item = next(iter(item)) … if first_item and isinstance(first_item, for…   đúng → 14   sai → 4
14  L63: if name == "extra_forms":   đúng → 15   sai → 18
15  L66: for subitem in item:   lặp → 16   thoát vòng lặp → 4
16  L67: if isinstance(subitem, forms.BaseForm):   sai → 15   đúng → 17
17  L68: media += subitem.media   → 15
18  L72: media += first_item.media   → 4
19  L75: if table_media:   đúng → 20   sai → 27
20  L76–79: table = context.get("table") … if context.get("filterset") or getattr(table…   đúng → 21   sai → 22
21  L80: media += FILTER_MEDIA   → 22
22  L81: if table:   đúng → 23   sai → 27
23  L82–83: media += DEFAULT_TABLE_MEDIA … if getattr(table, "configuration_form", None…   đúng → 24   sai → 25
24  L84: media += table.configuration_form.media   → 25
25  L85: if getattr(table, "exportable", False):   đúng → 26   sai → 27
26  L86: media += table.export_form.media + table.export_form.columns_form.media   → 27
27  L87: if extra_js:   đúng → 28   sai → 29
28  L88: media += forms.Media(   → 29
29  L91: if extra_css:   đúng → 30   sai → 31
30  L92: media += forms.Media(css={"all": extra_css.split(",")})   → 31
31  L93: return media   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L41→L42 (Đúng)
  2. L41→L43 (Sai)
  3. L47→L49 (Đúng)
  4. L47→L56 (Sai)
  5. L56→L57 (Đúng)
  6. L56→L58 (Sai)
  7. L58→L59 (Đúng)
  8. L58→L60 (Sai)
  9. L60→L46 (Sai)
  10. L60→L61 (Đúng)
  11. L62→L46 (Sai)
  12. L62→L63 (Đúng)
  13. L63→L66 (Đúng)
  14. L63→L72 (Sai)
  15. L66→L46 (thoát vòng lặp)
  16. L66→L67 (lặp)
  17. L67→L66 (Sai)
  18. L67→L68 (Đúng)
  19. L75→L76 (Đúng)
  20. L75→L87 (Sai)
  21. L79→L80 (Đúng)
  22. L79→L81 (Sai)
  23. L81→L82 (Đúng)
  24. L81→L87 (Sai)
  25. L83→L84 (Đúng)
  26. L83→L85 (Sai)
  27. L85→L86 (Đúng)
  28. L85→L87 (Sai)
  29. L87→L88 (Đúng)
  30. L87→L91 (Sai)
  31. L91→L92 (Đúng)
  32. L91→L93 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U007_form_media.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.templatetags.form_media`
- Chữ ký gọi: `def form_media(context, always_base=False, extra_js=None, extra_css=None, table_media=False)`
- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB.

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
| `U007-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U007_form_media.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
