# V2-229 · `SubmissionsListView.drafts` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_229_SubmissionsListView_drafts.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-229-BB-03 | Biên | `len(drafts) == 0` (vòng lặp 0 lần) | stub truy vấn trả về `[]` | `view.drafts` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-04 | Cận biên | `len(drafts) == 1` (vòng lặp 1 lần) | stub truy vấn trả về `[d1]` | `view.drafts` | Trả về `[d1]` với `d1.event is request.event` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-05 | Cận biên | `len(drafts) == 2` (vòng lặp 2 lần) | stub truy vấn trả về `[d1, d2]` | `view.drafts` | Trả về `[d1, d2]` với `d1.event is request.event` và `d2.event is request.event` | Đúng như kết quả mong đợi | Pass |
