# U065 · `EventDashboardView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U065_EventDashboardView_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U065-BB-06 | Biên | ngày: 06-10 (from) | event 06-10..06-12; mock now=2026-06-10 | GET dashboard event | Không có tile đếm ngược; running_day==1; running_day_total==3 | Đúng như kết quả mong đợi | Pass |
| U065-BB-07 | Biên | ngày: 06-12 (to) | mock now=2026-06-12 | GET dashboard event | running_day==3; không có tile 'since end' | Đúng như kết quả mong đợi | Pass |
| U065-BB-08 | Biên | talk: P3; submission: 0; speaker: 0 | event không có submission nào; 0 mail đã gửi | GET dashboard event | Không có tile sessions/proposals; có tile submitters (large 0, priority 60) và tile 'sent emails' large 0 priority 80 | Đúng như kết quả mong đợi | Pass |
| U065-BB-09 | Cận biên | ngày: 06-08 (from-2) | mock now()=2026-06-08 12:00 (tz event) | GET dashboard event | tiles có {'large':2,'small':'days until event start','priority':10}; không có running_day | Đúng như kết quả mong đợi | Pass |
| U065-BB-10 | Cận biên | ngày: 06-09 (from-1) | mock now=2026-06-09 | GET dashboard event | tile large 1, small số ít 'day until event start' | Đúng như kết quả mong đợi | Pass |
| U065-BB-11 | Cận biên | ngày: 06-11 (from+1) | mock now=2026-06-11 | GET dashboard event | running_day==2; running_day_total==3 | Đúng như kết quả mong đợi | Pass |
| U065-BB-12 | Cận biên | ngày: 06-13 (to+1) | mock now=2026-06-13 | GET dashboard event | tile {'large':1,'small':'day since event end','priority':80}; không có running_day | Đúng như kết quả mong đợi | Pass |
| U065-BB-13 | Cận biên | talk: P2 (accepted 1) | talk_count 0; accepted 1; confirmed 0 | GET dashboard event | Tile sessions large 1; legend unconfirmed color 'danger'; small mong đợi 'session' số ít, thực tế 'sessions' vì ngettext dùng talk_count=0 [NGHI LỖI: số ít/nhiều tính theo talk_count chứ không theo giá trị large] | XFAIL (NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large) | XFAIL |
| U065-BB-14 | Cận biên | submission: 1 | 1 submission rejected | GET dashboard event | Tile proposals large 1 priority 60; legend accepted 0, rejected 1 | Đúng như kết quả mong đợi | Pass |
| U065-BB-15 | Cận biên | speaker: 1 | 1 speaker có session được chấp nhận | GET dashboard event | Tile speakers large 1, url speakers + '?role=speaker', priority 56; không có tile submitters | Đúng như kết quả mong đợi | Pass |
