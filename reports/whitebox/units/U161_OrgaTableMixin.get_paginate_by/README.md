# U161 · `OrgaTableMixin.get_paginate_by`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 672–686 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U161_OrgaTableMixin_get_paginate_by.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
672      def get_paginate_by(self, queryset=None):
673          # When combined with ListView, MultipleObjectMixin.get_context_data()
674          # calls get_paginate_by() before the table is created. Return None
675          # to prevent ListView from double-paginating — the table handles it.
676          # We inject page_obj from the table’s paginator in get_context_data().
677          if self.table_class and not hasattr(self, "_table_page_size"):
678              return None
679          if saved_size := getattr(self, "_table_page_size", None):
680              saved_size = self._clamp_page_size(saved_size)
681          return (
682              self._requested_page_size()
683              or saved_size
684              or getattr(self, "paginate_by", None)
685              or self.DEFAULT_PAGINATION
686          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L677: if self.table_class and (not hasattr(self, '_table_page_siz…"}
  B2["L678: return None"]
  B3{"L679: if (saved_size := getattr(self, '_table_page_size', None))"}
  B4["L680: saved_size = self._clamp_page_size(saved_size)"]
  B5["L681: return ("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L677→L678 (Đúng) | U161-WB-03 |
| 2 | L677→L679 (Sai) | U161-WB-01, U161-WB-02 |
| 3 | L679→L680 (Đúng) | U161-WB-02 |
| 4 | L679→L681 (Sai) | U161-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U161-WB-01 | Kịch bản dựng trong test: orga table mixin get paginate by falls back to paginate by and default | assert ViewWithPaginateBy().get_paginate_by() == 30; assert ViewDefault().get_paginate_by() == OrgaTableMixin.DEFAULT_PAGINATION | L677→L679 (Sai); L679→L681 (Sai) | Pass |
| U161-WB-02 | Kịch bản dựng trong test: orga table mixin get paginate by prefers requested size over saved | assert View().get_paginate_by() == 40 | L677→L679 (Sai); L679→L680 (Đúng) | Pass |
| U161-WB-03 | Kịch bản dựng trong test: orga table mixin get paginate by returns none when table class without saved size | assert View().get_paginate_by() is None | L677→L678 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U161-WB-01: `Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_falls_back_to_paginate_by_and_default`
- U161-WB-02: `Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_prefers_requested_size_over_saved`
- U161-WB-03: `Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_returns_none_when_table_class_without_saved_size`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
