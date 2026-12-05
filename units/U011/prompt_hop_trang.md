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
- Mã unit: `U011`
- Tên unit: `TableExportForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/common/forms/exports.py`, dòng `27`–`105`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  27 |     def __init__(
  28 |         self,
  29 |         *args,
  30 |         event,
  31 |         user,
  32 |         table_class,
  33 |         table=None,
  34 |         require_name=False,
  35 |         can_save=False,
  36 |         form_id="",
  37 |         **kwargs,
  38 |     ):
  39 |         self.event = event
  40 |         self.user = user
  41 |         self.table_class = table_class
  42 |         super().__init__(*args, **kwargs)
  43 |         if not require_name and can_save:
  44 |             self.fields["save"] = forms.BooleanField(
  45 |                 label=_("Save export"),
  46 |                 required=False,
  47 |                 help_text=_(
  48 |                     "You can re-run a saved export to download current data in the same format."
  49 |                 ),
  50 |             )
  51 |         saving = "save" in self.fields and (
  52 |             self.is_bound
  53 |             and self.fields["save"].widget.value_from_datadict(
  54 |                 self.data, self.files, self.add_prefix("save")
  55 |             )
  56 |         )
  57 |         self.fields["name"].required = require_name or not self.is_bound or saving
  58 |         self.serializers = get_table_serializers(event)
  59 |         self.fields["serializer"] = forms.ChoiceField(
  60 |             label=_("Export format"),
  61 |             choices=[
  62 |                 (identifier, serializer.verbose_name)
  63 |                 for identifier, serializer in self.serializers.items()
  64 |             ],
  65 |             widget=SegmentedRadioSelect,
  66 |             initial=self.instance.serializer or "csv",
  67 |         )
  68 |         posted_serializer = self.fields["serializer"].widget.value_from_datadict(
  69 |             self.data, self.files, self.add_prefix("serializer")
  70 |         )
  71 |         self.option_field_names = []
  72 |         options = self.instance.serializer_options or {}
  73 |         for serializer in self.serializers.values():
  74 |             for name, field in serializer.option_fields(event).items():
  75 |                 saved = options.get(name)
  76 |                 if saved is not None and (
  77 |                     not isinstance(field, forms.ChoiceField) or field.valid_value(saved)
  78 |                 ):
  79 |                     field.initial = saved
  80 |                 if self.is_bound and serializer.identifier != posted_serializer:
  81 |                     field.required = False
  82 |                 field_name = f"{serializer.identifier}_{name}"
  83 |                 self.fields[field_name] = field
  84 |                 self.option_field_names.append((serializer.identifier, field_name))
  85 | 
  86 |         self.live_table = table is not None
  87 |         self.table = table or self._build_table()
  88 |         self.from_list_url = self.is_bound and "filters" in self.data
  89 |         self.fresh_config = not self.is_bound and not self.instance.pk
  90 |         self.filter_data = self._get_filter_data()
  91 |         # The toolbar dialog renders no filter widgets, so an unbound form
  92 |         # for a live table skips building the (query-heavy) filterset.
  93 |         self.filterset = None
  94 |         if table is None or self.is_bound:
  95 |             self.filterset = build_filterset(
  96 |                 table_class, event, user, {}, form_id=form_id
  97 |             )
  98 |         if self.filterset:
  99 |             self.filterset.data = self.filter_data
 100 |             self.filterset.apply_initials = self.from_list_url or self.fresh_config
 101 |         self.columns = self._get_columns()
 102 |         self.ordering = self._get_ordering()
 103 |         self.columns_form = TablePreferencesForm(
 104 |             table=self.table, export=True, selected=self.columns, ordering=self.ordering
 105 |         )
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 17, E = 23, V(G) = 8)

START → 1
1   L39–43: self.event = event … if not require_name and can_save:   đúng → 2   sai → 3
2   L44: self.fields["save"] = forms.BooleanField(   → 3
3   L51–72: saving = "save" in self.fields and ( … options = self.instance.serializer_options o…   → 4
4   L73: for serializer in self.serializers.values():   thoát vòng lặp → 11   lặp → 5
5   L74: for name, field in serializer.option_fields(event).items():   thoát vòng lặp → 4   lặp → 6
6   L75–76: saved = options.get(name) … if saved is not None and (   đúng → 7   sai → 8
7   L79: field.initial = saved   → 8
8   L80: if self.is_bound and serializer.identifier != posted_serializer:   sai → 10   đúng → 9
9   L81: field.required = False   → 10
10  L82–84: field_name = f"{serializer.identifier}_{name… … self.option_field_names.append((serializer.i…   → 5
11  L86–94: self.live_table = table is not None … if table is None or self.is_bound:   đúng → 12   sai → 13
12  L95: self.filterset = build_filterset(   → 13
13  L98: if self.filterset:   đúng → 14   sai → 15
14  L99–100: self.filterset.data = self.filter_data … self.filterset.apply_initials = self.from_li…   → 15
15  L101–103: self.columns = self._get_columns() … self.columns_form = TablePreferencesForm(   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L43→L44 (Đúng)
  2. L43→L51 (Sai)
  3. L73→L74 (lặp)
  4. L73→L86 (thoát vòng lặp)
  5. L74→L73 (thoát vòng lặp)
  6. L74→L75 (lặp)
  7. L76→L79 (Đúng)
  8. L76→L80 (Sai)
  9. L80→L81 (Đúng)
  10. L80→L82 (Sai)
  11. L94→L95 (Đúng)
  12. L94→L98 (Sai)
  13. L98→L101 (Sai)
  14. L98→L99 (Đúng)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U011_TableExportForm___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.forms.exports`
- Chữ ký gọi: `def __init__(self, *args, event, user, table_class, table=None, require_name=False, can_save=False, form_id='', **kwargs)`
- Phương thức của lớp `TableExportForm`
  - Hàm khởi tạo gốc: `def __init__(self, *args, event, user, table_class, table=None, require_name=False, can_save=False, form_id='', **kwargs)`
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
| `U011-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U011_TableExportForm___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
