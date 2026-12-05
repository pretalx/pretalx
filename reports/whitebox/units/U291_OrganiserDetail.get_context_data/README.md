# U291 · `OrganiserDetail.get_context_data`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/organiser.py`](../../../../src/pretalx/orga/views/organiser.py) dòng 336–343 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U291_OrganiserDetail_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
336      def get_context_data(self, **kwargs):
337          context = super().get_context_data(**kwargs)
338          if self.request.user.is_administrator and (
339              organiser := getattr(self.request, "organiser", None)
340          ):
341              context["submit_buttons_extra"] = [delete_link(organiser.orga_urls.delete)]
342          context["submit_buttons"] = [Button()]
343          return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L337–338: if self.request.user.is_administrator and (organiser := get…"}
  B2["L341: context[#quot;submit_buttons_extra#quot;] = [delete_link(organiser.or…"]
  B3["L342–343: context[#quot;submit_buttons#… … return context"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L338→L341 (Đúng) | U291-WB-01 |
| 2 | L338→L342 (Sai) | U291-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U291-WB-01 | Kịch bản dựng trong test: organiser detail get context data admin with organiser | assert ctx["submit_buttons_extra"] == ["delete:/orga/org/delete/"]; assert ctx["submit_buttons"] == ["save-btn"] | L338→L341 (Đúng) | Pass |
| U291-WB-02 | is_admin=False; has_organiser=True | assert "submit_buttons_extra" not in ctx; assert ctx["submit_buttons"] == ["save-btn"] | L338→L342 (Sai) | Pass |

Test tương ứng (pytest node id):

- U291-WB-01: `Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py::test_organiser_detail_get_context_data_admin_with_organiser`
- U291-WB-02: `Unit/bo_test_c2/test_U291_OrganiserDetail_get_context_data.py::test_organiser_detail_get_context_data_without_delete_button[False-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
