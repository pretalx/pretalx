# U048 · `build_changelog` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/changelog.py` (dòng 11–62)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U048_build_changelog.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U048-BB-07 | Biên | schedules: P2 / n=0 | Event chưa release | build_changelog(event) | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U048-BB-08 | Biên | limit: P2 / limit=1 | Release v1,v2,v3 | limit=1 | Trả về [v3]; v3.previous_schedule == v2 (đã lấy limit+1 bản) | Đúng như kết quả mong đợi | Pass |
| U048-BB-09 | Biên | limit: P3 / limit=3 (n) | như trên | limit=3 | Trả về [v3,v2,v1]; v1.previous_schedule None | Đúng như kết quả mong đợi | Pass |
| U048-BB-10 | Cận biên | schedules: P1 / n=1, không slot | Release v1 không slot | limit=None | [v1]; v1.scheduled_talks == []; v1.previous_schedule None | Đúng như kết quả mong đợi | Pass |
| U048-BB-11 | Cận biên | limit: P2 / limit=2 (n-1) | Release v1,v2,v3 | limit=2 | Trả về [v3,v2]; v2.previous_schedule == v1 | Đúng như kết quả mong đợi | Pass |
| U048-BB-12 | Cận biên | limit: P3 / limit=4 (n+1) | như trên | limit=4 | Trả về [v3,v2,v1] | Đúng như kết quả mong đợi | Pass |
| U048-BB-13 | Cận biên | limit: P4 / limit=0 | như trên | limit=0 | Đặc tả hợp lý: [] ; thực tế trả toàn bộ [v3,v2,v1] vì limit=0 falsy [NGHI LỖI: limit=0 bị coi như không giới hạn] | XFAIL (NGHI LỖI: limit=0 bị coi như không giới hạn) | XFAIL |
