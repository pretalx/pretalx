# U261 · `RoomViewSet.get_unversioned_serializer_class`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/room.py`](../../../../src/pretalx/api/views/room.py) dòng 62–65 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U261_RoomViewSet_get_unversioned_serializer_class.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
62      def get_unversioned_serializer_class(self):
63          if self.request.method not in SAFE_METHODS or self.has_perm("update"):
64              return RoomOrgaSerializer
65          return RoomSerializer
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L63: if self.request.method not in SAFE_METHODS or self.has_perm…"}
  B2["L64: return RoomOrgaSerializer"]
  B3["L65: return RoomSerializer"]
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
| 1 | L63→L64 (Đúng) | U261-WB-02 |
| 2 | L63→L65 (Sai) | U261-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U261-WB-01 | method='GET'; can_update=False | expected=<class 'pretalx.api.serializers.room.RoomSerializer'> ¦ assert view.get_unversioned_serializer_class() is expected | L63→L65 (Sai) | Pass |
| U261-WB-02 | method='GET'; can_update=True | expected=<class 'pretalx.api.serializers.room.RoomOrgaSerializer'> ¦ assert view.get_unversioned_serializer_class() is expected | L63→L64 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U261-WB-01: `Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py::test_room_get_unversioned_serializer_class[GET-False-RoomSerializer]`
- U261-WB-02: `Unit/bo_test_c2/test_U261_RoomViewSet_get_unversioned_serializer_class.py::test_room_get_unversioned_serializer_class[GET-True-RoomOrgaSerializer]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
