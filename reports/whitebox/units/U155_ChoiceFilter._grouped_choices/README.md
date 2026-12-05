# U155 · `ChoiceFilter._grouped_choices`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 311–321 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U155_ChoiceFilter__grouped_choices.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U155_ChoiceFilter__grouped_choices.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
311      def _grouped_choices(self):
312          grouped = []
313          for choice in self.choices:
314              group = str(choice.group or "")
315              if group and grouped and grouped[-1][0] == group:
316                  grouped[-1][1].append((choice.value, choice.label))
317              elif group:
318                  grouped.append((group, [(choice.value, choice.label)]))
319              else:
320                  grouped.append((choice.value, choice.label))
321          return grouped
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L312: grouped = []"]
  B2{"L313: for choice in self.choices"}
  B3{"L314–315: if group and grouped and (grouped[-1][0] == group)"}
  B4["L316: grouped[-1][1].append((choice.value, choice.label))"]
  B5{"L317: if group"}
  B6["L318: grouped.append((group, [(choice.value, choice.label)]))"]
  B7["L320: grouped.append((choice.value, choice.label))"]
  B8["L321: return grouped"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B8
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B2
  B7 --> B2
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L313→L314 (lặp) | U155-WB-01 |
| 2 | L313→L321 (thoát vòng lặp) | U155-WB-01 |
| 3 | L315→L316 (Đúng) | U155-WB-01 |
| 4 | L315→L317 (Sai) | U155-WB-01 |
| 5 | L317→L318 (Đúng) | U155-WB-01 |
| 6 | L317→L320 (Sai) | U155-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U155-WB-01 | Kịch bản dựng trong test: choice filter grouped choices handles grouped and ungrouped entries | assert choice_filter._grouped_choices() == [ ("Group 1", [("a", "Alpha"), ("b", "Beta")]), ("c", "Gamma"), ("Group 2", [("d", "Delta")]), ] | L313→L314 (lặp); L313→L321 (thoát vòng lặp); L315→L316 (Đúng); L315→L317 (Sai); L317→L318 (Đúng); L317→L320 (Sai) | Pass |

Test tương ứng (pytest node id):

- U155-WB-01: `Unit/bo_test_c2/test_U155_ChoiceFilter__grouped_choices.py::test_choice_filter_grouped_choices_handles_grouped_and_ungrouped_entries`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
