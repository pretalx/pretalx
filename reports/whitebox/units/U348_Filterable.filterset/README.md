# U348 · `Filterable.filterset`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/mixins.py`](../../../../src/pretalx/common/views/mixins.py) dòng 84–94 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U348_Filterable_filterset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U348_Filterable_filterset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
82      @context
83      @cached_property
84      def filterset(self):
85          context = self.get_filter_context()
86          filters = self.get_view_filters(context)
87          if not filters:
88              return None
89          return TableFilterSet(
90              filters,
91              data=self.request.GET,
92              context=context,
93              form_id=f"filter-form-{self.filter_table_name}",
94          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L85–87: if not filters"}
  B2["L88: return None"]
  B3["L89: return TableFilterSet("]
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
| 1 | L87→L88 (Đúng) | U348-WB-02 |
| 2 | L87→L89 (Sai) | U348-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U348-WB-01 | Kịch bản dựng trong test: builds table filterset | assert isinstance(result, FakeTableFilterSet); assert captured["filters"] == ["filter-a"]; assert captured["data"] == request.GET; … (+1 assert) | L87→L89 (Sai) | Pass |
| U348-WB-02 | Kịch bản dựng trong test: returns none when no filters | assert view.filterset is None | L87→L88 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U348-WB-01: `Unit/bo_test_c2/test_U348_Filterable_filterset.py::test_filterable_filterset_builds_table_filterset`
- U348-WB-02: `Unit/bo_test_c2/test_U348_Filterable_filterset.py::test_filterable_filterset_returns_none_when_no_filters`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
