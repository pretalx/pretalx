# U218 · `SubmissionContent._formset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 576–596)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U218_SubmissionContent__formset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.cfp.request_resources | E1: True; E0: False → None | - | không có biên số – chỉ phân hoạch |
| request.method | M1: POST (bound); M2: GET (unbound) | - | không có biên số – chỉ phân hoạch |
| self.submission | S1: submission có sẵn; S0: None (trang /new) | - | không có biên số – chỉ phân hoạch |
| số resource của submission | ≥0 | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U218-BB-01 | request_resources: E1; request.method: M1; self.submission: S1 | user orga; event E; submission ABC có 1 resource; request_resources=True | POST resource-TOTAL_FORMS=1, resource-INITIAL_FORMS=0, ... | Formset bound (is_bound=True), data=request.POST, files=request.FILES, prefix 'resource', queryset = ABC.resources.all() | Đúng như kết quả mong đợi | Pass |
| U218-BB-02 | request_resources: E1; request.method: M2; self.submission: S0 | user orga; request_resources=True; GET /orga/event/e/submissions/new | GET | Formset với queryset Resource.objects.none() → 0 form | Đúng như kết quả mong đợi | Pass |
| U218-BB-03 | request_resources: E0 | user orga; event E; submission ABC; cfp.request_resources=False | GET trang ABC, truy cập view._formset | None | Đúng như kết quả mong đợi | Pass |
