# U141 · `EventWizardPluginForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 701–735)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U141_EventWizardPluginForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U141-BB-05 | Biên | plugin: 0 | mock get_all_plugins_grouped() trả {} | EventWizardPluginForm() | form.grouped_plugins=={}; 'plugins' không được tạo thành MultipleChoiceField mới (form.fields không có 'plugins' hoặc giữ field khai báo mặc định) | Đúng như kết quả mong đợi | Pass |
| U141-BB-06 | Biên | plugin: 1; copy_from_event: P1 | 1 nhóm ('feature','Features') có plugin module 'pretalx_a' | EventWizardPluginForm() | fields['plugins'] là MultipleChoiceField, required=False, choices==[('Features',[('pretalx_a', <name>)])], initial==[] | Đúng như kết quả mong đợi | Pass |
| U141-BB-07 | Cận biên | plugin: 2 (2 nhóm) | nhóm 1: pretalx_a; nhóm 2: pretalx_b | EventWizardPluginForm() | choices có 2 nhóm theo thứ tự; widget PluginSelectWidget có plugins=[a,b] | Đúng như kết quả mong đợi | Pass |
