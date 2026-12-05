# U021 · `ApiPermission._has_permission` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/permissions.py` (dòng 29–85)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U021_ApiPermission__has_permission.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U021-BB-10 | Biên | coverage: P2 / total=0 | request.event=None, request.organiser=O chưa có event; token.all_events=False | endpoint organiser-level, action='list' | Trả về False | Đúng như kết quả mong đợi | Pass |
| U021-BB-11 | Biên | coverage: P1 / total=1, uncovered=0 | O có 1 event E1; token.limit_events=[E1], all_events=False; user có quyền | request.event=None, action='list' | Trả về True | Đúng như kết quả mong đợi | Pass |
| U021-BB-12 | Cận biên | coverage: P3 / total=2, uncovered=1 | O có E1,E2; token.limit_events=[E1], all_events=False | request.event=None, action='list' | Trả về False | Đúng như kết quả mong đợi | Pass |
