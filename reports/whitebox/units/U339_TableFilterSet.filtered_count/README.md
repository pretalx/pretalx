# U339 · `TableFilterSet.filtered_count`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 602–605 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U339_TableFilterSet_filtered_count.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U339_TableFilterSet_filtered_count.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
601      @cached_property
602      def filtered_count(self):
603          if self._filtered_qs is None:
604              return 0
605          return self._filtered_qs.count()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L603: if self._filtered_qs is None"}
  B2["L604: return 0"]
  B3["L605: return self._filtered_qs.count()"]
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
| 1 | L603→L604 (Đúng) | U339-WB-02 |
| 2 | L603→L605 (Sai) | U339-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U339-WB-01 | Kịch bản dựng trong test: table filter set filtered count delegates to queryset count | assert filter_set.filtered_count == 7 | L603→L605 (Sai) | Pass |
| U339-WB-02 | Kịch bản dựng trong test: table filter set filtered count returns zero when none | assert filter_set.filtered_count == 0 | L603→L604 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U339-WB-01: `Unit/bo_test_c2/test_U339_TableFilterSet_filtered_count.py::test_table_filter_set_filtered_count_delegates_to_queryset_count`
- U339-WB-02: `Unit/bo_test_c2/test_U339_TableFilterSet_filtered_count.py::test_table_filter_set_filtered_count_returns_zero_when_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
