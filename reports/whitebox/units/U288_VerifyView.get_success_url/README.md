# U288 · `VerifyView.get_success_url`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/auth.py`](../../../../src/pretalx/orga/views/auth.py) dòng 83–87 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U288_VerifyView_get_success_url.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
83      def get_success_url(self, user):
84          target = reverse("orga:event.list")
85          if self.request.user == user:
86              return self.request.session.pop("verification_next", None) or target
87          return build_login_redirect_url(None, target)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L84–85: if self.request.user == user"}
  B2["L86: return self.request.session.pop(#quot;verification_next#quot;, None) …"]
  B3["L87: return build_login_redirect_url(None, target)"]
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
| 1 | L85→L86 (Đúng) | U288-WB-02 |
| 2 | L85→L87 (Sai) | U288-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U288-WB-01 | Kịch bản dựng trong test: verify view get success url builds login redirect for other user | assert result == f"/login/?next={reverse('orga:event.list')}"; assert captured["args"] == (None, reverse("orga:event.list")) | L85→L87 (Sai) | Pass |
| U288-WB-02 | Kịch bản dựng trong test: verify view get success url falls back to event list for same user | assert result == reverse("orga:event.list") | L85→L86 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U288-WB-01: `Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py::test_verify_view_get_success_url_builds_login_redirect_for_other_user`
- U288-WB-02: `Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py::test_verify_view_get_success_url_falls_back_to_event_list_for_same_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
