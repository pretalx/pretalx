# U186 · `PretalxTable._validate_ordering`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 422–433 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U186_PretalxTable__validate_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U186_PretalxTable__validate_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
422      def _validate_ordering(self, ordering):
423          if not ordering:
424              return ordering
425          sortable = self._get_sortable_column_names()
426          valid_ordering = []
427          seen_columns = set()
428          for field in ordering:
429              column_name = field.removeprefix("-")
430              if column_name in sortable and column_name not in seen_columns:
431                  valid_ordering.append(field)
432                  seen_columns.add(column_name)
433          return valid_ordering or None
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L423: if not ordering"}
  B2["L424: return ordering"]
  B3["L425–427: sortable = self._get_sortable… … seen_columns = set()"]
  B4{"L428: for field in ordering"}
  B5{"L429–430: if column_name in sortable and column_name not in seen_colu…"}
  B6["L431–432: valid_ordering.append(field) … seen_columns.add(column_name)"]
  B7["L433: return valid_ordering or None"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B7
  B5 -- Sai --> B4
  B5 -- Đúng --> B6
  B6 --> B4
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L423→L424 (Đúng) | U186-WB-01 |
| 2 | L423→L425 (Sai) | U186-WB-01 |
| 3 | L428→L429 (lặp) | U186-WB-01 |
| 4 | L428→L433 (thoát vòng lặp) | U186-WB-01 |
| 5 | L430→L428 (Sai) | U186-WB-01 |
| 6 | L430→L431 (Đúng) | U186-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U186-WB-01 | Kịch bản dựng trong test: pretalx table validate ordering branches | assert table._validate_ordering(None) is None; assert table._validate_ordering([]) == []; assert table._validate_ordering(["pk", "actions", "static_col", "missing"]) is None; … (+1 assert) | L423→L424 (Đúng); L423→L425 (Sai); L428→L429 (lặp); L428→L433 (thoát vòng lặp); L430→L428 (Sai); L430→L431 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U186-WB-01: `Unit/bo_test_c2/test_U186_PretalxTable__validate_ordering.py::test_pretalx_table_validate_ordering_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
