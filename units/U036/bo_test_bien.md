# U036 · `ReviewTable._load_all_scores` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 770–817)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U036_ReviewTable__load_all_scores.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U036-BB-05 | Biên | 1 giá trị | mean; 1 review c1=3 | _load_all_scores() | _scores_cache[S1.pk][c1.pk] == 3.0 | Đúng như kết quả mong đợi | Pass |
| U036-BB-06 | Biên | làm tròn x.x5 | mean; 1 review c1=2.25 | _load_all_scores() | _scores_cache[S1.pk][c1.pk] == 2.2 (round nửa chẵn) [NGHI LỖI: có thể kỳ vọng 2.3] | Đúng như kết quả mong đợi | Pass |
| U036-BB-07 | Cận biên | 2 giá trị (median chẵn) | median; giá trị 1,2 | _load_all_scores() | _scores_cache[S1.pk][c1.pk] == 1.5 | Đúng như kết quả mong đợi | Pass |
| U036-BB-08 | Cận biên | làm tròn quanh x.x5: 2.26 | mean; 1 review c1=2.26 | _load_all_scores() | _scores_cache[S1.pk][c1.pk] == 2.3 | Đúng như kết quả mong đợi | Pass |
