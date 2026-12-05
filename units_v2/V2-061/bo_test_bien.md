# V2-061 · `PermissionRequired.permission_action` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_061_PermissionRequired_permission_action.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-061-BB-08 | Biên | len(self.kwargs) == 0 (rỗng, falsy) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={} | Trả về 'edit' | Đúng như kết quả mong đợi | Pass |
| V2-061-BB-09 | Cận biên | len(self.kwargs) == 1 (khác rỗng, không chứa pk/code) | create_permission_required=None, write_permission_required='event.update', _check_permission('event.update')=True | kwargs={'event': 'demo'} | Trả về 'create' | Đúng như kết quả mong đợi | Pass |
