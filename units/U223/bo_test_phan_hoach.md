# U223 · `validate_unique_track_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/track.py` (dòng 8–19)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U223_validate_unique_track_name.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| track.event_id / track.name | P1: có cả hai; P2: thiếu event hoặc name rỗng (bỏ qua) | - | không có biên số – chỉ phân hoạch |
| tên trùng với track khác cùng event | P1: không trùng | P2: trùng (so sánh str) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U223-BB-01 | event_id/name: P1; tên trùng: P1 | ev có track 'Web' | Track(event=ev,name='AI') | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U223-BB-02 | event_id/name: P1; tên trùng: P1 (chính nó) | track 'AI' đã lưu, sửa lại cùng tên | validate(track) | Không lỗi (exclude pk) | Đúng như kết quả mong đợi | Pass |
| U223-BB-03 | event_id/name: P2 | Track(name='AI') chưa gán event | validate_unique_track_name(track) | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U223-BB-04 | tên trùng: P2 | ev có track 'AI' | Track(event=ev,name='AI') | ValidationError {'name': 'You already have a track by this name!'} | Đúng như kết quả mong đợi | Pass |
