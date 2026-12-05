# U162 · `OrgaTableMixin.get_table_pagination`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 712–728 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U162_OrgaTableMixin_get_table_pagination.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
712      def get_table_pagination(self, table):
713          # We never paginate when drag-sorting a table or when printing
714          if getattr(table, "is_dragsort", False):
715              return False
716          if self.request.GET.get("paginate") == "0" and self.is_table_print:
717              return False
718          paginate = super().get_table_pagination(table)
719          if (
720              paginate
721              and self.request.user.is_authenticated
722              and (size := self._requested_page_size())
723          ):
724              preferences = self.request.user.get_event_preferences(
725                  getattr(table, "event", None)
726              )
727              preferences.set(f"tables.{table.name}.page_size", size, commit=True)
728          return paginate
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L714: if getattr(table, 'is_dragsort', False)"}
  B2["L715: return False"]
  B3{"L716: if self.request.GET.get('paginate') == '0' and self.is_tabl…"}
  B4["L717: return False"]
  B5{"L718–719: if paginate and self.request.user.is_authenticated and (siz…"}
  B6["L724–727: preferences = self.request.us… … preferences.set(f#quot;tables…"]
  B7["L728: return paginate"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L714→L715 (Đúng) | U162-WB-02 |
| 2 | L714→L716 (Sai) | U162-WB-03, U162-WB-01, U162-WB-04 |
| 3 | L716→L717 (Đúng) | U162-WB-03 |
| 4 | L716→L718 (Sai) | U162-WB-01, U162-WB-04 |
| 5 | L719→L724 (Đúng) | U162-WB-01 |
| 6 | L719→L728 (Sai) | U162-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U162-WB-01 | Kịch bản dựng trong test: orga table mixin get table pagination persists page size for authenticated user | assert result == {"per_page": 25}; assert saved_prefs == [("tables.talks.page_size", 25, True)] | L714→L716 (Sai); L716→L718 (Sai); L719→L724 (Đúng) | Pass |
| U162-WB-02 | Kịch bản dựng trong test: orga table mixin get table pagination false for dragsort | assert view.get_table_pagination(table) is False | L714→L715 (Đúng) | Pass |
| U162-WB-03 | Kịch bản dựng trong test: orga table mixin get table pagination false for print | assert view.get_table_pagination(table) is False | L714→L716 (Sai); L716→L717 (Đúng) | Pass |
| U162-WB-04 | Kịch bản dựng trong test: orga table mixin get table pagination skips preference when unauthenticated | assert view.get_table_pagination(table) == {"per_page": 25} | L714→L716 (Sai); L716→L718 (Sai); L719→L728 (Sai) | Pass |

Test tương ứng (pytest node id):

- U162-WB-01: `Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_persists_page_size_for_authenticated_user`
- U162-WB-02: `Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_false_for_dragsort`
- U162-WB-03: `Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_false_for_print`
- U162-WB-04: `Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py::test_orga_table_mixin_get_table_pagination_skips_preference_when_unauthenticated`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
