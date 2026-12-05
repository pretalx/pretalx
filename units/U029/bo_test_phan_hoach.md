# U029 · `SubmissionsEditView.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 582–630)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U029_SubmissionsEditView_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| formset | P1: None; P2: hợp lệ | P3: không hợp lệ → render lại | không có biên số – chỉ phân hoạch |
| form.instance.state | P1: khác DRAFT; P2: DRAFT | - | không có biên số – chỉ phân hoạch |
| thay đổi (form/qform/formset has_changed) | P1: có ít nhất 1; P2: không | - | không có biên số – chỉ phân hoạch |
| POST action | P1: 'dedraft'; P2: 'submit'/thiếu | - | không có biên số – chỉ phân hoạch |
| submission_limit_message | P1: None; P2: có thông báo | - | không có biên số – chỉ phân hoạch |
| instance.access_code | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U029-BB-01 | formset: P2; form.instance.state: P1; thay đổi (form/qform/formset has_changed): P1; POST action: P2; submission_limit_message: P1; instance.access_code: P2 | submission submitted, resource formset hợp lệ; đổi title | POST title mới (không action) | apply_field_changes gọi với ['title']; log_action 'pretalx.submission.update' có old/new data; message saved; redirect object.urls.user_base | Đúng như kết quả mong đợi | Pass |
| U029-BB-02 | formset: P1; form.instance.state: P1; thay đổi (form/qform/formset has_changed): P2 | submission submitted, không có formset | POST dữ liệu giống cũ | Không log; message saved; redirect user_base | Đúng như kết quả mong đợi | Pass |
| U029-BB-03 | formset: P1; form.instance.state: P2; thay đổi (form/qform/formset has_changed): P1; POST action: P1; submission_limit_message: P1; instance.access_code: P1 | submission DRAFT code 'ABC' có access_code 'K1' | POST action=dedraft | Redirect tới reverse('cfp:event.cfp.restart', event, code='ABC') + '?access_code=K1' | Đúng như kết quả mong đợi | Pass |
| U029-BB-04 | formset: P1; form.instance.state: P2; POST action: P1; submission_limit_message: P1; instance.access_code: P2 | submission DRAFT code 'ABC', không access_code | POST action=dedraft | Redirect tới reverse('cfp:event.cfp.restart', event, code='ABC') (không query) | Đúng như kết quả mong đợi | Pass |
| U029-BB-05 | formset: P1; form.instance.state: P2; POST action: P1; submission_limit_message: P2 | submission_limit=1, user đã có 1 submitted; submission DRAFT | POST action=dedraft | messages success saved + error giới hạn; redirect user_base | Đúng như kết quả mong đợi | Pass |
| U029-BB-06 | formset: P1; form.instance.state: P2; POST action: P2; submission_limit_message: P1 | submission DRAFT | POST action=submit | Lưu draft; message saved; redirect user_base; không log | Đúng như kết quả mong đợi | Pass |
| U029-BB-07 | formset: P3; form.instance.state: P1 | submission submitted, resource formset URL sai | POST | Trả về self.get(): render form lại, không lưu | Đúng như kết quả mong đợi | Pass |
