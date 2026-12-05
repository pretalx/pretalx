# U236 · `times`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/times.py`](../../../../src/pretalx/common/templatetags/times.py) dòng 11–20 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_common_tt_times_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_times_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
10  @register.filter
11  def times(text: str):
12      """Add a tag that really really really could be a standard tag."""
13      if text is None:
14          return ""
15      str_text = str(text)
16      if str_text == "1":
17          return _("once")
18      if str_text == "2":
19          return _("twice")
20      return _("{number} times").format(number=str_text)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L13: if text is None"}
  B2["L14: return #quot;#quot;"]
  B3{"L15–16: if str_text == '1'"}
  B4["L17: return _(#quot;once#quot;)"]
  B5{"L18: if str_text == '2'"}
  B6["L19: return _(#quot;twice#quot;)"]
  B7["L20: return _(#quot;{number} times#quot;).format(number=str_text)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L13→L14 (Đúng) | U236-WB-04 |
| 2 | L13→L15 (Sai) | U236-WB-03, U236-WB-01, U236-WB-02 |
| 3 | L16→L17 (Đúng) | U236-WB-02 |
| 4 | L16→L18 (Sai) | U236-WB-03, U236-WB-01 |
| 5 | L18→L19 (Đúng) | U236-WB-03 |
| 6 | L18→L20 (Sai) | U236-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U236-WB-01 | value='0' | expected='0 times' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L18 (Sai); L18→L20 (Sai) | Pass |
| U236-WB-02 | value=1 | expected='once' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L17 (Đúng) | Pass |
| U236-WB-03 | value=2 | expected='twice' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L18 (Sai); L18→L19 (Đúng) | Pass |
| U236-WB-04 | value=None | expected='' ¦ assert str(times(value)) == expected | L13→L14 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U236-WB-01: `Unit/whitebox/test_common_tt_times_units.py::test_times[0-0 times]`
- U236-WB-02: `Unit/whitebox/test_common_tt_times_units.py::test_times[1-once0]`
- U236-WB-03: `Unit/whitebox/test_common_tt_times_units.py::test_times[2-twice0]`
- U236-WB-04: `Unit/whitebox/test_common_tt_times_units.py::test_times[None-]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
