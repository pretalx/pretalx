# V2-097 · `AccessCodeSendForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 58–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_097_AccessCodeSendForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-097-BB-05 | Biên | `len(tracks) == 0`, `len(submission_types) == 0` | `valid_until=None` | `tracks=[]`, `submission_types=[]` | Không liệt kê track hay session type; có câu chung `"submit a proposal to our CfP."` | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-06 | Cận biên | `len(tracks) == 1` (`0 + 1`) | `submission_types=[]`, `valid_until=None` | `tracks=[Track("A")]` | Chứa `"track(s): A."` (không có dấu phẩy) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-07 | Cận biên | `len(tracks) == 2` (`1 + 1`) | `submission_types=[]`, `valid_until=None` | `tracks=[Track("A"), Track("B")]` | Chứa `"track(s): A, B."` (nối bằng `", "`) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-08 | Cận biên | `len(submission_types) == 1` (`0 + 1`) | `tracks=[]`, `valid_until=None` | `submission_types=[Type("Talk")]` | Chứa `"session type(s): Talk."` (không có dấu phẩy) | Đúng như kết quả mong đợi | Pass |
| V2-097-BB-09 | Cận biên | `len(submission_types) == 2` (`1 + 1`) | `tracks=[]`, `valid_until=None` | `submission_types=[Type("Talk"), Type("Workshop")]` | Chứa `"session type(s): Talk, Workshop."` (nối bằng `", "`) | Đúng như kết quả mong đợi | Pass |
