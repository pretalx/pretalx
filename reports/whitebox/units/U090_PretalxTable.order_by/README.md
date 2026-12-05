# U090 · `PretalxTable.order_by`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 306–335 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 1 |
| File test | [`test_U090_PretalxTable_order_by.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U090_PretalxTable_order_by.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
305      @tables.Table.order_by.setter
306      def order_by(self, value):
307          """Override order_by setter to prevent django_tables2 from re-ordering.
308  
309          After our configure() method applies custom multi-column ordering, we set
310          _ordering_applied=True. This prevents RequestConfig from triggering the
311          default ordering mechanism which doesn't handle function-based columns
312          correctly in multi-column scenarios.
313          """
314          if self._ordering_applied:
315              # Don't re-order - just update the display value for sort indicators.
316              order_by = value or ()
317              order_by = order_by.split(",") if isinstance(order_by, str) else order_by
318              valid = []
319              for alias in order_by:
320                  name = OrderBy(alias).bare
321                  if name in self.columns and self.columns[name].orderable:
322                      valid.append(alias)
323              # Preserve the lower sort levels if we only received a primary sort
324              if len(valid) == 1 and len(self._order_by) >= 2:
325                  seen = {OrderBy(valid[0]).bare}
326                  for level in self._order_by[1:]:
327                      name = OrderBy(level).bare
328                      if name not in seen:
329                          valid.append(str(level))
330                          seen.add(name)
331                  valid = valid[:MAX_SORT_LEVELS]
332              self._order_by = OrderByTuple(valid)
333          else:
334              # Use parent's setter which includes ordering
335              tables.Table.order_by.fset(self, value)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L314: if self._ordering_applied"}
  B2["L316–318: order_by = value or () … valid = []"]
  B3{"L319: for alias in order_by"}
  B4{"L320–321: if name in self.columns and self.columns[name].orderable"}
  B5["L322: valid.append(alias)"]
  B6{"L324: if len(valid) == 1 and len(self._order_by) #gt;= 2"}
  B7["L325: seen = {OrderBy(valid[0]).bare}"]
  B8{"L326: for level in self._order_by[1:]"}
  B9{"L327–328: if name not in seen"}
  B10["L329–330: valid.append(str(level)) … seen.add(name)"]
  B11["L331: valid = valid[:MAX_SORT_LEVELS]"]
  B12["L332: self._order_by = OrderByTuple(valid)"]
  B13["L335: tables.Table.order_by.fset(self, value)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B13
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B6
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> B3
  B6 -- Đúng --> B7
  B6 -- Sai --> B12
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B11
  B9 -- Sai --> B8
  B9 -- Đúng --> B10
  B10 --> B8
  B11 --> B12
  B12 --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L314→L316 (Đúng) | U090-WB-01 |
| 2 | L314→L335 (Sai) | U090-WB-01 |
| 3 | L319→L320 (lặp) | U090-WB-01 |
| 4 | L319→L324 (thoát vòng lặp) | U090-WB-01 |
| 5 | L321→L319 (Sai) | U090-WB-01 |
| 6 | L321→L322 (Đúng) | U090-WB-01 |
| 7 | L324→L325 (Đúng) | U090-WB-01 |
| 8 | L324→L332 (Sai) | U090-WB-01 |
| 9 | L326→L327 (lặp) | U090-WB-01 |
| 10 | L326→L331 (thoát vòng lặp) | U090-WB-01 |
| 11 | L328→L326 (Sai) | U090-WB-01 |
| 12 | L328→L329 (Đúng) | U090-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U090-WB-01 | Kịch bản dựng trong test: pretalx table order by setter branches | assert tuple(table.order_by) == ("title",); assert tuple(table.order_by) == (); assert tuple(table.order_by) == ("title", "state"); … (+2 assert) | L314→L316 (Đúng); L314→L335 (Sai); L319→L320 (lặp); L319→L324 (thoát vòng lặp); L321→L319 (Sai); L321→L322 (Đúng); L324→L325 (Đúng); L324→L332 (Sai); L326→L327 (lặp); L326→L331 (thoát vòng lặp); L328→L326 (Sai); L328→L329 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U090-WB-01: `Unit/bo_test_c2/test_U090_PretalxTable_order_by.py::test_pretalx_table_order_by_setter_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
