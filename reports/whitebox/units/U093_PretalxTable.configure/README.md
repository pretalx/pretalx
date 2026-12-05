# U093 · `PretalxTable.configure`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 530–578 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 16 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 21 − 16 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 1 |
| File test | [`test_U093_PretalxTable_configure.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U093_PretalxTable_configure.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
530      def configure(self, request):
531          columns = None
532          ordering = None
533          page_size = None
534          # The print view (only ever accessed via HTMX) can override the
535          # user’s saved column preferences.
536          if request.headers.get("HX-Pretalx-Print"):
537              available = set(self.columns.names())
538              override_columns = [
539                  c for c in request.GET.getlist("print") if c and c in available
540              ]
541          else:
542              override_columns = []
543  
544          # If an ordering has been specified as a query parameter, save it as the
545          # user's preferred ordering for this table.
546          if request.user.is_authenticated:
547              preferences = request.user.get_event_preferences(self.event)
548              saved_ordering = preferences.get(f"tables.{self.name}.ordering")
549  
550              if new_ordering := request.GET.getlist(self.prefixed_order_by_field):
551                  ordering = self._merge_ordering(new_ordering, saved_ordering)
552                  if ordering := self._validate_ordering(ordering):
553                      preferences.set(
554                          f"tables.{self.name}.ordering", ordering, commit=True
555                      )
556              else:
557                  # Validate saved ordering in case columns have been removed
558                  # (e.g., deleted questions)
559                  ordering = self._validate_ordering(saved_ordering)
560  
561              columns = preferences.get(f"tables.{self.name}.columns")
562              page_size = preferences.get(f"tables.{self.name}.page_size")
563  
564          if override_columns:
565              columns = override_columns
566          columns = columns or self.default_columns
567          self._set_columns(columns)
568          self._prefetch_column_data()
569  
570          if ordering:
571              # Apply our custom ordering that handles multi-column sorting with
572              # function-based columns correctly. We modify the underlying queryset
573              # directly and set _order_by for display purposes only.
574              self.data.data = self._apply_ordering(self.data.data, ordering)
575              self._order_by = OrderByTuple(ordering)
576              self._ordering_applied = True
577  
578          return page_size
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L531–536: if request.headers.get('HX-Pretalx-Print')"}
  B2["L537–538: available = set(self.columns.… … override_columns = ["]
  B3["L542: override_columns = []"]
  B4{"L546: if request.user.is_authenticated"}
  B5{"L547–550: if (new_ordering := request.GET.getlist(self.prefixed_order…"}
  B6{"L551–552: if (ordering := self._validate_ordering(ordering))"}
  B7["L553: preferences.set("]
  B8["L559: ordering = self._validate_ordering(saved_ordering)"]
  B9["L561–562: columns = preferences.get(f#q… … page_size = preferences.get(f…"]
  B10{"L564: if override_columns"}
  B11["L565: columns = override_columns"]
  B12{"L566–570: if ordering"}
  B13["L574–576: self.data.data = self._apply_… … self._ordering_applied = True"]
  B14["L578: return page_size"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B10
  B5 -- Đúng --> B6
  B5 -- Sai --> B8
  B6 -- Đúng --> B7
  B6 -- Sai --> B9
  B7 --> B9
  B8 --> B9
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L536→L537 (Đúng) | U093-WB-01 |
| 2 | L536→L542 (Sai) | U093-WB-01 |
| 3 | L546→L547 (Đúng) | U093-WB-01 |
| 4 | L546→L564 (Sai) | U093-WB-01 |
| 5 | L550→L551 (Đúng) | U093-WB-01 |
| 6 | L550→L559 (Sai) | U093-WB-01 |
| 7 | L552→L553 (Đúng) | U093-WB-01 |
| 8 | L552→L561 (Sai) | U093-WB-01 |
| 9 | L564→L565 (Đúng) | U093-WB-01 |
| 10 | L564→L566 (Sai) | U093-WB-01 |
| 11 | L570→L574 (Đúng) | U093-WB-01 |
| 12 | L570→L578 (Sai) | U093-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U093-WB-01 | Kịch bản dựng trong test: pretalx table configure branches | assert table.configure(req1) is None; assert table.columns["title"].visible is True; assert table.columns["state"].visible is True; … (+12 assert) | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) | Pass |

Test tương ứng (pytest node id):

- U093-WB-01: `Unit/bo_test_c2/test_U093_PretalxTable_configure.py::test_pretalx_table_configure_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
