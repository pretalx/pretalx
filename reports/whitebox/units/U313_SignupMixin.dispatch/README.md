# U313 · `SignupMixin.dispatch`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/talk.py`](../../../../src/pretalx/agenda/views/talk.py) dòng 319–326 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U139_CRUDView_get_url_pattern.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py), [`test_U313_SignupMixin_dispatch.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U313_SignupMixin_dispatch.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
319      def dispatch(self, request, *args, **kwargs):
320          if not request.user.is_authenticated:
321              return redirect(
322                  build_login_redirect_url(
323                      request.event, self.submission.urls.public, fragment="signup"
324                  )
325              )
326          return super().dispatch(request, *args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L320: if not request.user.is_authenticated"}
  B2["L321: return redirect("]
  B3["L326: return super().dispatch(request, *args, **kwargs)"]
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
| 1 | L320→L321 (Đúng) | U313-WB-01 |
| 2 | L320→L326 (Sai) | U313-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U313-WB-01 | Kịch bản dựng trong test: signup mixin dispatch redirects anonymous user | assert response.status_code == 302; assert response["Location"] == "/login/?next=/event/talk/ABC/#signup"; assert calls == [(event, "/event/talk/ABC/", "signup")] | L320→L321 (Đúng) | Pass |
| U313-WB-02 | Kịch bản dựng trong test: signup mixin dispatch delegates for authenticated user | assert result == "dispatched"; assert calls == [(request, ("pos",), {"slug": "ABC"})] | L320→L326 (Sai) | Pass |

Test tương ứng (pytest node id):

- U313-WB-01: `Unit/bo_test_c2/test_U139_CRUDView_get_url_pattern.py::test_signup_mixin_dispatch_redirects_anonymous_user`
- U313-WB-02: `Unit/bo_test_c2/test_U313_SignupMixin_dispatch.py::test_signup_mixin_dispatch_delegates_for_authenticated_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
