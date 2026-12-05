# U033 · `PretalxTable._apply_ordering`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 435–501 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 24 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 34 − 24 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 1 |
| File test | [`test_U033_PretalxTable__apply_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U033_PretalxTable__apply_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
435      def _apply_ordering(self, queryset, ordering):
436          """Apply multi-column ordering to the queryset, handling function-based columns.
437  
438          django_tables2's default ordering mechanism (TableQuerysetData.order_by) has a
439          limitation: when a column's order() method returns modified=True, it stops
440          processing subsequent columns. This means multi-column sorting doesn't work
441          when function-based columns are involved.
442  
443          This method applies all ordering ourselves by:
444          1. Iterating through all columns in the ordering
445          2. For function-based columns (FunctionOrderMixin), applying their annotation
446          3. For columns with apply_custom_ordering (like QuestionColumn), using that
447          4. For traditional columns, using their accessor
448          5. Applying all orderings at once with a single order_by() call
449  
450          This ensures multi-column sorting works correctly even when mixing function-based
451          and traditional columns.
452          """
453          if not ordering:
454              return queryset
455  
456          order_by_fields = []
457          for field in ordering:
458              descending = field.startswith("-")
459              column_name = field[1:] if descending else field
460              if column_name not in self.columns:
461                  continue
462  
463              bound_column = self.columns[column_name]
464              column = bound_column.column
465  
466              # Check if this is a FunctionOrderMixin column
467              if (
468                  hasattr(column, "apply_function_ordering")
469                  and column.order_function_lookup
470              ):
471                  queryset, order_keys = column.apply_function_ordering(
472                      queryset, descending
473                  )
474                  order_by_fields.extend(order_keys)
475              # Check if this column has apply_custom_ordering (e.g., QuestionColumn)
476              elif hasattr(column, "apply_custom_ordering"):
477                  queryset, order_keys = column.apply_custom_ordering(
478                      queryset, descending
479                  )
480                  order_by_fields.extend(order_keys)
481              elif bound_column.order_by:
482                  for accessor in bound_column.order_by:
483                      accessor_str = str(accessor)
484                      if descending and not accessor_str.startswith("-"):
485                          order_by_fields.append(f"-{accessor_str}")
486                      elif not descending and accessor_str.startswith("-"):
487                          order_by_fields.append(accessor_str[1:])
488                      else:
489                          order_by_fields.append(accessor_str)
490              elif self._is_model_field(column_name):
491                  order_key = f"-{column_name}" if descending else column_name
492                  order_by_fields.append(order_key)
493              # Skip columns that can't be ordered (e.g., deleted question columns)
494  
495          if order_by_fields:
496              # Add pk tiebreaker field here so it only goes to the db, not to
497              # the template-defining _order_by
498              order_by_fields.append("pk")
499              queryset = queryset.order_by(*order_by_fields)
500  
501          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L453: if not ordering"}
  B2["L454: return queryset"]
  B3["L456: order_by_fields = []"]
  B4{"L457: for field in ordering"}
  B5{"L458–460: if column_name not in self.columns"}
  B6["L461: continue"]
  B7{"L463–467: if hasattr(column, 'apply_function_ordering') and column.or…"}
  B8["L471–474: queryset, order_keys = column… … order_by_fields.extend(order_…"]
  B9{"L476: if hasattr(column, 'apply_custom_ordering')"}
  B10["L477–480: queryset, order_keys = column… … order_by_fields.extend(order_…"]
  B11{"L481: if bound_column.order_by"}
  B12{"L482: for accessor in bound_column.order_by"}
  B13{"L483–484: if descending and (not accessor_str.startswith('-'))"}
  B14["L485: order_by_fields.append(f#quot;-{accessor_str}#quot;)"]
  B15{"L486: if not descending and accessor_str.startswith('-')"}
  B16["L487: order_by_fields.append(accessor_str[1:])"]
  B17["L489: order_by_fields.append(accessor_str)"]
  B18{"L490: if self._is_model_field(column_name)"}
  B19["L491–492: order_key = f#quot;-{column_n… … order_by_fields.append(order_…"]
  B20{"L495: if order_by_fields"}
  B21["L498–499: order_by_fields.append(#quot;… … queryset = queryset.order_by(…"]
  B22["L501: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B20
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B4
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B4
  B11 -- Đúng --> B12
  B11 -- Sai --> B18
  B12 -- thoát vòng lặp --> B4
  B12 -- lặp --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B12
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B12
  B17 --> B12
  B18 -- Sai --> B4
  B18 -- Đúng --> B19
  B19 --> B4
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B22
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L453→L454 (Đúng) | U033-WB-01 |
| 2 | L453→L456 (Sai) | U033-WB-01 |
| 3 | L457→L458 (lặp) | U033-WB-01 |
| 4 | L457→L495 (thoát vòng lặp) | U033-WB-01 |
| 5 | L460→L461 (Đúng) | U033-WB-01 |
| 6 | L460→L463 (Sai) | U033-WB-01 |
| 7 | L467→L471 (Đúng) | U033-WB-01 |
| 8 | L467→L476 (Sai) | U033-WB-01 |
| 9 | L476→L477 (Đúng) | U033-WB-01 |
| 10 | L476→L481 (Sai) | U033-WB-01 |
| 11 | L481→L482 (Đúng) | U033-WB-01 |
| 12 | L481→L490 (Sai) | U033-WB-01 |
| 13 | L482→L457 (thoát vòng lặp) | U033-WB-01 |
| 14 | L482→L483 (lặp) | U033-WB-01 |
| 15 | L484→L485 (Đúng) | U033-WB-01 |
| 16 | L484→L486 (Sai) | U033-WB-01 |
| 17 | L486→L487 (Đúng) | U033-WB-01 |
| 18 | L486→L489 (Sai) | U033-WB-01 |
| 19 | L490→L457 (Sai) | U033-WB-01 |
| 20 | L490→L491 (Đúng) | U033-WB-01 |
| 21 | L495→L498 (Đúng) | U033-WB-01 |
| 22 | L495→L501 (Sai) | U033-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U033-WB-01 | Kịch bản dựng trong test: pretalx table apply ordering branches | assert table._apply_ordering(qs, []) is qs; assert table._apply_ordering(qs, ["missing", "static_col"]) is qs; assert qs.ordered_by == []; … (+2 assert) | L453→L454 (Đúng); L453→L456 (Sai); L457→L458 (lặp); L457→L495 (thoát vòng lặp); L460→L461 (Đúng); L460→L463 (Sai); L467→L471 (Đúng); L467→L476 (Sai); L476→L477 (Đúng); L476→L481 (Sai); L481→L482 (Đúng); L481→L490 (Sai); L482→L457 (thoát vòng lặp); L482→L483 (lặp); L484→L485 (Đúng); L484→L486 (Sai); L486→L487 (Đúng); L486→L489 (Sai); L490→L457 (Sai); L490→L491 (Đúng); L495→L498 (Đúng); L495→L501 (Sai) | Pass |

Test tương ứng (pytest node id):

- U033-WB-01: `Unit/bo_test_c2/test_U033_PretalxTable__apply_ordering.py::test_pretalx_table_apply_ordering_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
