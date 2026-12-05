# U091 · `PretalxTable._set_columns`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 385–413 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U091_PretalxTable__set_columns.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U091_PretalxTable__set_columns.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
385      def _set_columns(self, selected_columns):
386          available_column_names = self.columns.names()
387          valid_selected_columns = [
388              c
389              for c in selected_columns
390              if c in available_column_names
391              and (self.for_export or not self._is_export_only(c))
392          ]
393          visible_columns = [*valid_selected_columns, *self.exempt_columns]
394  
395          for column_name in available_column_names:
396              if column_name in visible_columns:
397                  self.columns.show(column_name)
398              else:
399                  self.columns.hide(column_name)
400  
401          # Rearrange the sequence to list selected columns first, followed by all remaining columns
402          self.sequence = [
403              *valid_selected_columns,
404              *[c for c in available_column_names if c not in valid_selected_columns],
405          ]
406  
407          if "pk" in self.sequence:
408              self.sequence.remove("pk")
409              self.sequence.insert(0, "pk")
410          if "actions" in self.sequence:
411              self.sequence.remove("actions")
412              self.sequence.append("actions")
413          self.__dict__.pop("export_columns", None)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L386–393: available_column_names = self… … visible_columns = [*valid_sel…"]
  B2{"L395: for column_name in available_column_names"}
  B3{"L396: if column_name in visible_columns"}
  B4["L397: self.columns.show(column_name)"]
  B5["L399: self.columns.hide(column_name)"]
  B6{"L402–407: if 'pk' in self.sequence"}
  B7["L408–409: self.sequence.remove(#quot;pk… … self.sequence.insert(0, #quot…"]
  B8{"L410: if 'actions' in self.sequence"}
  B9["L411–412: self.sequence.remove(#quot;ac… … self.sequence.append(#quot;ac…"]
  B10["L413: self.__dict__.pop(#quot;export_columns#quot;, None)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B2
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L395→L396 (lặp) | U091-WB-01 |
| 2 | L395→L402 (thoát vòng lặp) | U091-WB-01 |
| 3 | L396→L397 (Đúng) | U091-WB-01 |
| 4 | L396→L399 (Sai) | U091-WB-01 |
| 5 | L407→L408 (Đúng) | U091-WB-01 |
| 6 | L407→L410 (Sai) | U091-WB-01 |
| 7 | L410→L411 (Đúng) | U091-WB-01 |
| 8 | L410→L413 (Sai) | U091-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U091-WB-01 | Kịch bản dựng trong test: pretalx table set columns branches | assert table.sequence[0] == "pk"; assert table.sequence[-1] == "actions"; assert table.columns["state"].visible is True; … (+5 assert) | L395→L396 (lặp); L395→L402 (thoát vòng lặp); L396→L397 (Đúng); L396→L399 (Sai); L407→L408 (Đúng); L407→L410 (Sai); L410→L411 (Đúng); L410→L413 (Sai) | Pass |

Test tương ứng (pytest node id):

- U091-WB-01: `Unit/bo_test_c2/test_U091_PretalxTable__set_columns.py::test_pretalx_table_set_columns_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
