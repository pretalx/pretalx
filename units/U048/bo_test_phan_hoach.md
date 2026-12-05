# U048 · `build_changelog` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changelog.py` (dòng 11–62)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U048_build_changelog.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| published_schedules(event) | P1: >=1 schedule đã release | P2: không có (trả []) | số schedule n: 0, 1, 3 |
| limit | P1: None (toàn bộ); P2: 1<=limit<n; P3: limit>=n | P4: 0 (falsy – coi như không giới hạn) | với n=3: 0, 1, 2, 3, 4 |
| slot (điều kiện lọc) | P1: room, start, submission khác null và is_visible=True | P2: room null; P3: start null; P4: is_visible=False; P5: submission null | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U048-BB-01 | schedules: P1; limit: P1; slot: P1 | Release v1,v2,v3 (v3 mới nhất), mỗi bản 1 slot hợp lệ | build_changelog(event, limit=None) | Trả về [v3,v2,v1]; previous_schedule: v3→v2, v2→v1, v1→None; scheduled_talks mỗi bản 1 slot | Đúng như kết quả mong đợi | Pass |
| U048-BB-02 | slot: P1 (submission đã xóa/withdrawn) | Slot của v1 trỏ submission đã withdrawn (pretalx không có trạng thái deleted) | limit=None | Vẫn lấy (Submission.all_objects); slot.submission.event is event; slot.room/schedule được gán thủ công | Đúng như kết quả mong đợi | Pass |
| U048-BB-03 | slot: P2 | v1 có slot hợp lệ S1 và slot room=None | limit=None | v1.scheduled_talks == [S1] | Đúng như kết quả mong đợi | Pass |
| U048-BB-04 | slot: P3 | v1 có slot hợp lệ S1 và slot start=None | limit=None | v1.scheduled_talks == [S1] | Đúng như kết quả mong đợi | Pass |
| U048-BB-05 | slot: P4 | v1 có slot hợp lệ S1 và slot is_visible=False | limit=None | v1.scheduled_talks == [S1] | Đúng như kết quả mong đợi | Pass |
| U048-BB-06 | slot: P5 | v1 có slot hợp lệ S1 và slot break (submission=None) | limit=None | v1.scheduled_talks == [S1] | Đúng như kết quả mong đợi | Pass |
