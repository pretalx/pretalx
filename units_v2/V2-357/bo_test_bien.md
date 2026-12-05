# V2-357 · `SubmissionStats.raw_submission_timeline_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-357-BVA-01 | Cận biên | số ngày khác nhau = 0 (cận dưới của biên `1`) | `ActivityLog.objects.filter` trả về `[]` | `submissions=[s1]`, `logs=[]` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-02 | Biên | số ngày khác nhau = 1 (đúng biên `len(dates) == 1`) | `ActivityLog.objects.filter` trả về 1 log ngày `2026-05-10` | `submissions=[s1]`, `logs=[2026-05-10 12:00:00Z]` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-03 | Cận biên | số ngày khác nhau = 2 (cận trên `len(dates) == 2`, cách nhau +1 ngày) | `ActivityLog.objects.filter` trả về 2 log ngày `2026-05-10` và `2026-05-11` | `submissions=[s1, s2]`, `logs=[2026-05-10 12:00:00Z, 2026-05-11 12:00:00Z]` | Trả về `[{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-04 | Biên | khoảng cách ngày ở biên cuối ngày / đầu ngày kế tiếp (`23:59:59` → `+1 giây` = `00:00:00` ngày sau) | `event.tz = UTC` | `logs=[2026-05-10 23:59:59Z, 2026-05-11 00:00:00Z]` | Tách thành 2 ngày khác nhau: `[{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
