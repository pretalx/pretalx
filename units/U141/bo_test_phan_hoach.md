# U141 · `EventWizardPluginForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 701–735)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U141_EventWizardPluginForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| get_all_plugins_grouped() | P1: rỗng (không plugin) → return sớm; P2: có ≥1 plugin | - | số plugin: 0, 1, 2 |
| copy_from_event | P1: None; P2: event có plugin_list giao với plugin khả dụng; P3: plugin_list chứa module không khả dụng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U141-BB-01 | get_all_plugins_grouped(): P2; copy_from_event: P1 | 1 nhóm ('feature','Features') có plugin 'pretalx_a', 'pretalx_b' | EventWizardPluginForm() | fields['plugins'] là MultipleChoiceField, required=False, initial==[] | Đúng như kết quả mong đợi | Pass |
| U141-BB-02 | get_all_plugins_grouped(): P2; copy_from_event: P2 | plugin khả dụng: pretalx_a, pretalx_b; source.plugin_list=['pretalx_a'] | EventWizardPluginForm(copy_from_event=source) | fields['plugins'].initial == ['pretalx_a'] | Đúng như kết quả mong đợi | Pass |
| U141-BB-03 | get_all_plugins_grouped(): P2; copy_from_event: P3 | plugin khả dụng: pretalx_a, pretalx_b; source.plugin_list=['pretalx_x'] | EventWizardPluginForm(copy_from_event=source) | fields['plugins'].initial == [] (bỏ 'pretalx_x') | Đúng như kết quả mong đợi | Pass |
| U141-BB-04 | get_all_plugins_grouped(): P1; copy_from_event: P1 | mock get_all_plugins_grouped() trả {} | EventWizardPluginForm() | form.grouped_plugins=={}; return sớm, 'plugins' không được tạo thành MultipleChoiceField mới | Đúng như kết quả mong đợi | Pass |
