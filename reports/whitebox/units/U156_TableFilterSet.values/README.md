# U156 · `TableFilterSet.values`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/filters.py`](../../../../src/pretalx/common/tables/filters.py) dòng 507–522 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_U156_TableFilterSet_values.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U156_TableFilterSet_values.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
506      @cached_property
507      def values(self):
508          if self.apply_initials and not self._has_any_param():
509              self._apply_initials()
510          values = {}
511          for name, table_filter in self.filters.items():
512              data = self.data
513              # We check availability lazy on demand, otherwise we would
514              # eval filter choices unnecessarily, which can include expensive
515              # query counts.
516              if (
517                  any(param in data for param in table_filter.get_params())
518                  and not table_filter.is_available()
519              ):
520                  data = QueryDict()
521              values[name] = table_filter.value = table_filter.parse(data)
522          return values
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L508: if self.apply_initials and (not self._has_any_param())"}
  B2["L509: self._apply_initials()"]
  B3["L510: values = {}"]
  B4{"L511: for (name, table_filter) in self.filters.items()"}
  B5{"L512–516: if any((param in data for param in table_filter.get_params(…"}
  B6["L520: data = QueryDict()"]
  B7["L521: values[name] = table_filter.value = table_filter.parse(data)"]
  B8["L522: return values"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> B4
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L508→L509 (Đúng) | U156-WB-01 |
| 2 | L508→L510 (Sai) | U156-WB-02 |
| 3 | L511→L512 (lặp) | U156-WB-02, U156-WB-01 |
| 4 | L511→L522 (thoát vòng lặp) | U156-WB-02, U156-WB-01 |
| 5 | L516→L520 (Đúng) | U156-WB-02 |
| 6 | L516→L521 (Sai) | U156-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U156-WB-01 | Kịch bản dựng trong test: table filter set values applies initials when no params present | assert filter_set.values == {"state": "accepted"}; assert f_initial.value == "accepted"; assert f_initial.available_calls == 1 | L508→L509 (Đúng); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L521 (Sai) | Pass |
| U156-WB-02 | Kịch bản dựng trong test: table filter set values uses empty querydict when unavailable | assert filter_set.values == {"track": ""}; assert f_unavailable.available_calls == 1; assert f_unavailable.parse_calls == [QueryDict()] | L508→L510 (Sai); L511→L512 (lặp); L511→L522 (thoát vòng lặp); L516→L520 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U156-WB-01: `Unit/bo_test_c2/test_U156_TableFilterSet_values.py::test_table_filter_set_values_applies_initials_when_no_params_present`
- U156-WB-02: `Unit/bo_test_c2/test_U156_TableFilterSet_values.py::test_table_filter_set_values_uses_empty_querydict_when_unavailable`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
