# U100 · `get_all_talk_warnings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 171–236)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U100_get_all_talk_warnings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U100-BB-03 | Biên | talks: P2 / 0 | Schedule rỗng | get_all_talk_warnings(sch) | {} | Đúng như kết quả mong đợi | Pass |
| U100-BB-04 | Biên | filter: updated = filter | T1.updated=2026-06-01 12:00:00, T1 chồng T2 (updated cũ) | filter_updated=2026-06-01 12:00:00 | result có T1 (updated__gte) có 'room_overlap'; T2 không có trong result | Đúng như kết quả mong đợi | Pass |
| U100-BB-05 | Cận biên | talks: 1, không xung đột | 1 talk trong availability | get_all_talk_warnings(sch) | {} (talk không có cảnh báo không được đưa vào) | Đúng như kết quả mong đợi | Pass |
| U100-BB-06 | Cận biên | talks: 2, chồng cùng room | T1 10:00-11:00, T2 10:30-11:30 cùng room | filter_updated=None | result có T1 và T2, mỗi cái chứa cảnh báo 'room_overlap' | Đúng như kết quả mong đợi | Pass |
| U100-BB-07 | Cận biên | filter: updated = filter-1s | T1.updated=11:59:59, T1 chồng T2 | filter_updated=12:00:00 | T1 không có trong result | Đúng như kết quả mong đợi | Pass |
| U100-BB-08 | Cận biên | filter: updated = filter+1s | T1.updated=12:00:01, T1 chồng T2 | filter_updated=12:00:00 | T1 có trong result | Đúng như kết quả mong đợi | Pass |
