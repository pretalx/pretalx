# U340 · `title_segment`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/page_title.py`](../../../../src/pretalx/common/templatetags/page_title.py) dòng 10–13 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_common_tt_page_title_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_page_title_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 9  @register.filter(is_safe=True)
10  def title_segment(value):
11      """Strip a page title segment and add the separator."""
12      value = value.strip().removesuffix("::").strip()
13      return f"{value} :: " if value else ""
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L12–13: value = value.strip().removes… … return f#quot;{value} :: #quo…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `value` (L13) | biểu thức ba ngôi | Đúng: U340-WB-02 | Sai: U340-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U340-WB-01 | value='   ' | expected='' ¦ assert title_segment(value) == expected | value = Sai | Pass |
| U340-WB-02 | value='  Schedule ::  ' | expected='Schedule :: ' ¦ assert title_segment(value) == expected | value = Đúng | Pass |

Test tương ứng (pytest node id):

- U340-WB-01: `Unit/whitebox/test_common_tt_page_title_units.py::test_title_segment[   -]`
- U340-WB-02: `Unit/whitebox/test_common_tt_page_title_units.py::test_title_segment[  Schedule ::  -Schedule :: ]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
