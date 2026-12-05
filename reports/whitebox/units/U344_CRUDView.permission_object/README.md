# U344 · `CRUDView.permission_object`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 520–523 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U344_CRUDView_permission_object.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U344_CRUDView_permission_object.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
519      @cached_property
520      def permission_object(self):
521          if self.is_generic:
522              return self.get_generic_permission_object()
523          return self.get_permission_object()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L521: if self.is_generic"}
  B2["L522: return self.get_generic_permission_object()"]
  B3["L523: return self.get_permission_object()"]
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
| 1 | L521→L522 (Đúng) | U344-WB-02 |
| 2 | L521→L523 (Sai) | U344-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U344-WB-01 | is_generic=False | expected='instance-perm-obj' ¦ assert view.permission_object == expected | L521→L523 (Sai) | Pass |
| U344-WB-02 | is_generic=True | expected='generic-perm-obj' ¦ assert view.permission_object == expected | L521→L522 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U344-WB-01: `Unit/bo_test_c2/test_U344_CRUDView_permission_object.py::test_crud_view_permission_object[False-instance-perm-obj]`
- U344-WB-02: `Unit/bo_test_c2/test_U344_CRUDView_permission_object.py::test_crud_view_permission_object[True-generic-perm-obj]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
