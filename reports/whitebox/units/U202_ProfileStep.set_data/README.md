# U202 · `ProfileStep.set_data`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/steps.py`](../../../../src/pretalx/cfp/flow/steps.py) dòng 427–438 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 5 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 6 − 5 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U202_ProfileStep_set_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U202_ProfileStep_set_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
427      def set_data(self, data):
428          super().set_data(data)
429          # The ProfilePictureWidget stores the chosen action (upload, select_N,
430          # remove, keep) in a hidden input ``avatar_action`` that lives outside
431          # cleaned_data.  Persist it so the widget can reconstruct the correct
432          # state when the form is later rebuilt from session storage.
433          if hasattr(self, "request") and self.request.method == "POST":
434              avatar_action = self.request.POST.get("avatar_action")
435              if avatar_action and avatar_action != "keep":
436                  self.cfp_session["data"][self.identifier]["avatar_action"] = (
437                      avatar_action
438                  )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L428–433: if hasattr(self, 'request') and self.request.method == 'POS…"}
  B2{"L434–435: if avatar_action and avatar_action != 'keep'"}
  B3["L436: self.cfp_session[#quot;data#quot;][self.identifier][#quot;avatar_action#quot;] …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 -- Đúng --> B3
  B2 -- Sai --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L433→L434 (Đúng) | U202-WB-01, U202-WB-03 |
| 2 | L433→thoát hàm (Sai) | U202-WB-02 |
| 3 | L435→L436 (Đúng) | U202-WB-03 |
| 4 | L435→thoát hàm (Sai) | U202-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U202-WB-01 | request_obj=<WSGIRequest: POST '/profile/'> | expected_action=None ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| U202-WB-02 | request_obj=None | expected_action=None ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→thoát hàm (Sai) | Pass |
| U202-WB-03 | request_obj=<WSGIRequest: POST '/profile/'> | expected_action='upload' ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→L434 (Đúng); L435→L436 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U202-WB-01: `Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[request_obj2-None]`
- U202-WB-02: `Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[None-None]`
- U202-WB-03: `Unit/bo_test_c2/test_U202_ProfileStep_set_data.py::test_profile_step_set_data_persists_non_keep_avatar_action[request_obj4-upload]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
