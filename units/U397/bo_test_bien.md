# U397 · `SubmissionType.default_duration_display` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/type.py` (dòng 87–91)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U397_SubmissionType_default_duration_display.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U397-BB-03 | Biên | default_duration: 0 (P1) | - | default_duration=0 | '' | Đúng như kết quả mong đợi | Pass |
| U397-BB-04 | Biên | default_duration: 60 (P2) | - | default_duration=60 | 'Default duration: 1 hour' | Đúng như kết quả mong đợi | Pass |
| U397-BB-05 | Cận biên | default_duration: 1 (P2) | - | default_duration=1 | 'Default duration: 1 minute' (timesince dùng khoảng trắng không ngắt \xa0 giữa số và đơn vị) | Đúng như kết quả mong đợi | Pass |
| U397-BB-06 | Cận biên | default_duration: 59 / 61 (P2) | - | default_duration=59 / 61 | 'Default duration: 59 minutes' / 'Default duration: 1 hour, 1 minute' | Đúng như kết quả mong đợi | Pass |
