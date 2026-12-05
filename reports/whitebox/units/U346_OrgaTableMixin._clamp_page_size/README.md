# U346 · `OrgaTableMixin._clamp_page_size`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 688–693 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U346_OrgaTableMixin__clamp_page_size.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
688      def _clamp_page_size(self, size):
689          if max_page_size := getattr(
690              self, "max_page_size", settings.MAX_PAGINATION_LIMIT
691          ):
692              return min(max_page_size, size)
693          return size
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L689: if (max_page_size := getattr(self, 'max_page_size', setting…"}
  B2["L692: return min(max_page_size, size)"]
  B3["L693: return size"]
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
| 1 | L689→L692 (Đúng) | U346-WB-02 |
| 2 | L689→L693 (Sai) | U346-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U346-WB-01 | max_page_size=0; size=120 | expected=120 ¦ assert view._clamp_page_size(size) == expected | L689→L693 (Sai) | Pass |
| U346-WB-02 | max_page_size=50; size=120 | expected=50 ¦ assert view._clamp_page_size(size) == expected | L689→L692 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U346-WB-01: `Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py::test_orga_table_mixin_clamp_page_size[0-120-120]`
- U346-WB-02: `Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py::test_orga_table_mixin_clamp_page_size[50-120-50]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
