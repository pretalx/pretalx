# U265 · `SubmissionsEditView.signup_enabled`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 499–504 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 3 |
| File test | [`test_U265_SubmissionsEditView_signup_enabled.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
497      @context
498      @cached_property
499      def signup_enabled(self):
500          return (
501              self.request.event.get_feature_flag("attendee_signup")
502              and self.object.requires_signup
503              and self.object.state in SubmissionStates.accepted_states
504          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L500: return ("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.request.event.get_feature_flag("attendee_signup")` (L501) | toán hạng and | Đúng: U265-WB-01, U265-WB-03 | Sai: U265-WB-02 |
| 2 | `self.object.requires_signup` (L502) | toán hạng and | Đúng: U265-WB-03 | Sai: U265-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U265-WB-01 | flag=True; requires_signup=False; state=SubmissionStates.ACCEPTED | expected=False ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Sai | Pass |
| U265-WB-02 | flag=False; requires_signup=True; state=SubmissionStates.ACCEPTED | expected=False ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Sai | Pass |
| U265-WB-03 | flag=True; requires_signup=True; state=SubmissionStates.ACCEPTED | expected=True ¦ assert bool(view.signup_enabled) is expected | self.request.event.get_feature_flag("attendee_sig… = Đúng; self.object.requires_signup = Đúng | Pass |

Test tương ứng (pytest node id):

- U265-WB-01: `Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[True-False-accepted-False]`
- U265-WB-02: `Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[False-True-accepted-False]`
- U265-WB-03: `Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[True-True-accepted-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
