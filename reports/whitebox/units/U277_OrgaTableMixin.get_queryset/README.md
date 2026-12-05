# U277 · `OrgaTableMixin.get_queryset`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 662–670 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U277_OrgaTableMixin_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
662      def get_queryset(self):
663          # We use the table base queryset where possible
664          base_queryset = getattr(self.table_class, "base_queryset", None)
665          if (
666              base_queryset
667              and base_queryset.__func__ is not PretalxTable.base_queryset.__func__
668          ):
669              return base_queryset(self.request.event, self.request.user)
670          return super().get_queryset()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L664–665: if base_queryset and base_queryset.__func__ is not PretalxT…"}
  B2["L669: return base_queryset(self.request.event, self.request.user)"]
  B3["L670: return super().get_queryset()"]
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
| 1 | L665→L669 (Đúng) | U277-WB-02 |
| 2 | L665→L670 (Sai) | U277-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U277-WB-01 | Kịch bản dựng trong test: orga table mixin get queryset falls back to super | assert ViewWithDefault().get_queryset() == "super-qs"; assert ViewWithoutTable().get_queryset() == "super-qs" | L665→L670 (Sai) | Pass |
| U277-WB-02 | Kịch bản dựng trong test: orga table mixin get queryset uses custom table base queryset | assert View().get_queryset() == ("custom-qs", "EVT", "USR") | L665→L669 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U277-WB-01: `Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py::test_orga_table_mixin_get_queryset_falls_back_to_super`
- U277-WB-02: `Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py::test_orga_table_mixin_get_queryset_uses_custom_table_base_queryset`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
