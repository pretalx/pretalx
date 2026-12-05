# U239 · `GenericVerifyView.render_result`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/views/verification.py`](../../../../src/pretalx/common/views/verification.py) dòng 131–138 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U239_GenericVerifyView_render_result.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
131      def render_result(self, user, kind, error):
132          target_email = None
133          if user and not error:
134              target_email = user.pending_email if kind == KIND_CHANGE else user.email
135          context = self.get_context_data(
136              error=error, kind=kind, target_email=target_email
137          )
138          return self.render_to_response(context)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L132–133: if user and (not error)"}
  B2["L134: target_email = user.pending_email if kind == KIND_CHANGE el…"]
  B3["L135–138: context = self.get_context_da… … return self.render_to_respons…"]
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
| 1 | L133→L134 (Đúng) | U239-WB-02 |
| 2 | L133→L135 (Sai) | U239-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U239-WB-01 | user=None; kind='verify'; error='invalid' | expected_target_email=None ¦ assert context["error"] == error; assert context["kind"] == kind; assert context["target_email"] == expected_target_email; … (+2 assert) | L133→L135 (Sai) | Pass |
| U239-WB-02 | user=namespace(email='old@example.com', pending_email='new@example.com'); kind='change'; error=None | expected_target_email='new@example.com' ¦ assert context["error"] == error; assert context["kind"] == kind; assert context["target_email"] == expected_target_email; … (+2 assert) | L133→L134 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U239-WB-01: `Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py::test_generic_verify_view_render_result_branches[None-verify-invalid-None]`
- U239-WB-02: `Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py::test_generic_verify_view_render_result_branches[user0-change-None-new@example.com]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
