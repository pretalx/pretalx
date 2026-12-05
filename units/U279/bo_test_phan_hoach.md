# U279 · `ActionConfirmMixin.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 449–458)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U279_ActionConfirmMixin_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| action_text/action_title/action_object_name | P1: giá trị tĩnh; P2: callable -> gọi; P3: None | - | không có biên số – chỉ phân hoạch |
| action_confirm_color/label | P1: mặc định 'danger'/delete_button; P2: tuỳ biến | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U279-BB-01 | action_text/action_title/action_object_name: P1; action_confirm_color/label: P1 | View dùng mặc định action_text/action_title/action_confirm_*; action_object_name='Talk X' (tĩnh) | get_context_data() | ctx['action_text']=phrases.base.delete_warning, ctx['action_title']=delete_confirm_heading, ctx['action_object_name']='Talk X'; submit_buttons=[Button(color='danger', label=delete_button)]; submit_buttons_extra=[back_button] | Đúng như kết quả mong đợi | Pass |
| U279-BB-02 | action_text/action_title/action_object_name: P2; action_confirm_color/label: P2 | action_title = lambda: 'Huỷ talk X'; action_confirm_color='success', action_confirm_label='Confirm' | get_context_data(foo=1) | ctx['action_title']=='Huỷ talk X'; submit_buttons[0] color 'success', label 'Confirm'; ctx giữ foo=1 từ super | Đúng như kết quả mong đợi | Pass |
| U279-BB-03 | action_text/action_title/action_object_name: P3; action_confirm_color/label: P1 | action_object_name=None (mặc định) | get_context_data() | ctx['action_object_name'] is None; submit_buttons[0] color 'danger' | Đúng như kết quả mong đợi | Pass |
