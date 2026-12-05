# U101 · `get_line_parts`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/ascii.py`](../../../../src/pretalx/agenda/views/ascii.py) dòng 111–124 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_U059_draw_dt_line.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U059_draw_dt_line.py), [`test_U101_get_line_parts.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U101_get_line_parts.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
111  def get_line_parts(start1, start2, end1, end2, run1, run2, fill_char):
112      start_end = [end2, start2, start1, end1]
113      result = []
114      if run1 and (start2 or end2):
115          result.append("├")
116      elif run2 and (start1 or end1):
117          result.append("┤")
118      elif any(start_end):
119          result.append(get_separator(*map(bool, start_end)))
120      elif run1 or run2:
121          result.append(UD)
122      else:
123          result.append(fill_char)
124      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L112–114: if run1 and (start2 or end2)"}
  B2["L115: result.append(#quot;├#quot;)"]
  B3{"L116: if run2 and (start1 or end1)"}
  B4["L117: result.append(#quot;┤#quot;)"]
  B5{"L118: if any(start_end)"}
  B6["L119: result.append(get_separator(*map(bool, start_end)))"]
  B7{"L120: if run1 or run2"}
  B8["L121: result.append(UD)"]
  B9["L123: result.append(fill_char)"]
  B10["L124: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B10
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B10
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B10
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L114→L115 (Đúng) | U101-WB-02 |
| 2 | L114→L116 (Sai) | U101-WB-04, U101-WB-03, U101-WB-01 |
| 3 | L116→L117 (Đúng) | U101-WB-04 |
| 4 | L116→L118 (Sai) | U101-WB-03, U101-WB-01 |
| 5 | L118→L119 (Đúng) | U101-WB-03 |
| 6 | L118→L120 (Sai) | U101-WB-01 |
| 7 | L120→L121 (Đúng) | U101-WB-01 |
| 8 | L120→L123 (Sai) | U101-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U101-WB-01 | Kịch bản dựng trong test: draw dt line fills idle middle room | assert "CARD" in result; assert " " * 4 in result | L114→L116 (Sai); L116→L118 (Sai); L118→L120 (Sai); L120→L121 (Đúng); L120→L123 (Sai) | Pass |
| U101-WB-02 | start1=False; start2=True; end1=False; end2=False; run1=True; run2=False | expected='├' ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L115 (Đúng) | Pass |
| U101-WB-03 | start1=True; start2=False; end1=False; end2=False; run1=False; run2=False | expected=None ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L118 (Sai); L118→L119 (Đúng) | Pass |
| U101-WB-04 | start1=True; start2=False; end1=False; end2=False; run1=False; run2=True | expected='┤' ¦ assert result == [get_separator(False, False, True, False)]; assert result == [expected] | L114→L116 (Sai); L116→L117 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U101-WB-01: `Unit/bo_test_c2/test_U059_draw_dt_line.py::test_draw_dt_line_fills_idle_middle_room`
- U101-WB-02: `Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[False-True-False-False-True-False-\u251c]`
- U101-WB-03: `Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[True-False-False-False-False-False-None]`
- U101-WB-04: `Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[True-False-False-False-False-True-\u2524]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
