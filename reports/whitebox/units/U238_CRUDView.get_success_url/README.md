# U238 · `CRUDView.get_success_url`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/generic.py`](../../../../src/pretalx/common/views/generic.py) dòng 455–460 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U238_CRUDView_get_success_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
455      def get_success_url(self):
456          if self.next_url:
457              return self.next_url
458          if self.action == "delete" or self.detail_is_update:
459              return self.reverse("list")
460          return self.reverse("detail", instance=self.object)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L456: if self.next_url"}
  B2["L457: return self.next_url"]
  B3{"L458: if self.action == 'delete' or self.detail_is_update"}
  B4["L459: return self.reverse(#quot;list#quot;)"]
  B5["L460: return self.reverse(#quot;detail#quot;, instance=self.object)"]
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
| 1 | L456→L457 (Đúng) | U238-WB-02 |
| 2 | L456→L458 (Sai) | U238-WB-01, U238-WB-03 |
| 3 | L458→L459 (Đúng) | U238-WB-03 |
| 4 | L458→L460 (Sai) | U238-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U238-WB-01 | action='create'; detail_is_update=False | expected_call=('detail', 'OBJ') ¦ assert view.get_success_url() == expected_call | L456→L458 (Sai); L458→L460 (Sai) | Pass |
| U238-WB-02 | Kịch bản dựng trong test: crud view get success url prefers next url | assert view.get_success_url() == "/custom-next/" | L456→L457 (Đúng) | Pass |
| U238-WB-03 | action='delete'; detail_is_update=False | expected_call=('list', None) ¦ assert view.get_success_url() == expected_call | L456→L458 (Sai); L458→L459 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U238-WB-01: `Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_routes_by_action_and_detail_flag[create-False-expected_call2]`
- U238-WB-02: `Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_prefers_next_url`
- U238-WB-03: `Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py::test_crud_view_get_success_url_routes_by_action_and_detail_flag[delete-False-expected_call0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
