# U234 · `PretalxTable.current_ordering`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 362–371 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U234_PretalxTable_current_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U234_PretalxTable_current_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
361      @property
362      def current_ordering(self):
363          if not self.order_by:
364              return []
365          result = []
366          for field in self.order_by:
367              if field.startswith("-"):
368                  result.append({"column": field[1:], "direction": "desc"})
369              else:
370                  result.append({"column": field, "direction": "asc"})
371          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L363: if not self.order_by"}
  B2["L364: return []"]
  B3["L365: result = []"]
  B4{"L366: for field in self.order_by"}
  B5{"L367: if field.startswith('-')"}
  B6["L368: result.append({#quot;column#quot;: field[1:], #quot;direction#quot;: #quot;desc#quot;})"]
  B7["L370: result.append({#quot;column#quot;: field, #quot;direction#quot;: #quot;asc#quot;})"]
  B8["L371: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 --> B4
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L363→L364 (Đúng) | U234-WB-01 |
| 2 | L363→L365 (Sai) | U234-WB-01 |
| 3 | L366→L367 (lặp) | U234-WB-01 |
| 4 | L366→L371 (thoát vòng lặp) | U234-WB-01 |
| 5 | L367→L368 (Đúng) | U234-WB-01 |
| 6 | L367→L370 (Sai) | U234-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U234-WB-01 | Kịch bản dựng trong test: pretalx table current ordering | assert table.current_ordering == []; assert table.current_ordering == [ {"column": "title", "direction": "asc"}, {"column": "state", "direction": "desc"}, ] | L363→L364 (Đúng); L363→L365 (Sai); L366→L367 (lặp); L366→L371 (thoát vòng lặp); L367→L368 (Đúng); L367→L370 (Sai) | Pass |

Test tương ứng (pytest node id):

- U234-WB-01: `Unit/bo_test_c2/test_U234_PretalxTable_current_ordering.py::test_pretalx_table_current_ordering`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
