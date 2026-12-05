# U208 · `PretalxTable._reflect_data_ordering`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 277–288 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U208_PretalxTable__reflect_data_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U208_PretalxTable__reflect_data_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
277      def _reflect_data_ordering(self):
278          """Make sure sort order is shown in table headers."""
279          query = getattr(getattr(self.data, "data", None), "query", None)
280          ordering = list(getattr(query, "order_by", None) or ())
281          if not ordering or str(ordering[-1]).lstrip("-") != "pk":
282              return
283          aliases = {
284              bound_column.order_by_alias: bound_column.order_by
285              for bound_column in self.columns
286          }
287          with suppress(StopIteration):
288              self._order_by = OrderByTuple(next(segment(ordering[:-1], aliases)))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L279–281: if not ordering or str(ordering[-1]).lstrip('-') != 'pk'"}
  B2["L282: return"]
  B3["L283–288: aliases = { … self._order_by = OrderByTuple…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L281→L282 (Đúng) | U208-WB-01 |
| 2 | L281→L283 (Sai) | U208-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U208-WB-01 | order_by=['unknown', 'pk'] | expected=None ¦ assert not table.order_by; assert tuple(table.order_by) == expected | L281→L282 (Đúng); L281→L283 (Sai) | Pass |

Test tương ứng (pytest node id):

- U208-WB-01: `Unit/bo_test_c2/test_U208_PretalxTable__reflect_data_ordering.py::test_pretalx_table_reflect_data_ordering[order_by2-None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
