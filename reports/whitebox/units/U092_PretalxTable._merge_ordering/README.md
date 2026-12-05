# U092 · `PretalxTable._merge_ordering`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 518–528 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_U092_PretalxTable__merge_ordering.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U092_PretalxTable__merge_ordering.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
518      def _merge_ordering(self, new_ordering, saved_ordering):
519          """Merge new column click ordering with saved multi-column ordering.
520  
521          When user clicks a column header, we receive the new primary sort."""
522          new_ordering = [s for s in (new_ordering or []) if s]
523          saved_ordering = [s for s in (saved_ordering or []) if s]
524          if not saved_ordering or not new_ordering:
525              return new_ordering
526          if len(new_ordering) > 1 or len(saved_ordering) == 1:
527              return new_ordering[:MAX_SORT_LEVELS]
528          return [new_ordering[0], *saved_ordering[1:]][:MAX_SORT_LEVELS]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L522–524: if not saved_ordering or not new_ordering"}
  B2["L525: return new_ordering"]
  B3{"L526: if len(new_ordering) #gt; 1 or len(saved_ordering) == 1"}
  B4["L527: return new_ordering[:MAX_SORT_LEVELS]"]
  B5["L528: return [new_ordering[0], *saved_ordering[1:]][:MAX_SORT_LEV…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L524→L525 (Đúng) | U092-WB-01 |
| 2 | L524→L526 (Sai) | U092-WB-01 |
| 3 | L526→L527 (Đúng) | U092-WB-01 |
| 4 | L526→L528 (Sai) | U092-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U092-WB-01 | Kịch bản dựng trong test: pretalx table merge ordering branches | assert table._merge_ordering([], ["title"]) == []; assert table._merge_ordering(["title"], []) == ["title"]; assert table._merge_ordering(["title", "state"], ["code", "pk"]) == ["title", "state"]; … (+2 assert) | L524→L525 (Đúng); L524→L526 (Sai); L526→L527 (Đúng); L526→L528 (Sai) | Pass |

Test tương ứng (pytest node id):

- U092-WB-01: `Unit/bo_test_c2/test_U092_PretalxTable__merge_ordering.py::test_pretalx_table_merge_ordering_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
