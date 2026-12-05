# U318 · `ScheduleViewSet.release` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 174–198)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U318_ScheduleViewSet_release.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.data['version'] | P1: chuỗi mới, hợp lệ | P2: thiếu/rỗng; P3: trùng version đã release; P4: tên dành riêng/chứa '/' hoặc '.'/'..' | không có biên số – chỉ phân hoạch |
| request.data['comment'] | P1: thiếu/None/''; P2: chuỗi |  | không có biên số – chỉ phân hoạch |
| freeze_schedule | P1: thành công | P2: ném ScheduleReleaseError | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U318-BB-01 | version: P1; comment: P2; freeze: P1 | Event có WIP schedule với 1 talk; user orga có quyền release | POST /schedules/release/ {'version':'v1','comment':'first'} | 201; body = ScheduleSerializer(schedule v1); freeze_schedule gọi name='v1', notify_speakers=False, comment='first' | Đúng như kết quả mong đợi | Pass |
| U318-BB-02 | version: P1; comment: P1; freeze: P1 | như trên | {'version':'v2'} | 201; freeze_schedule comment=None | Đúng như kết quả mong đợi | Pass |
| U318-BB-03 | version: P2 | như trên | {} hoặc {'version':''} | 400, lỗi ở 'version'; freeze_schedule không được gọi | Đúng như kết quả mong đợi | Pass |
| U318-BB-04 | version: P3 | Đã release 'v1' | {'version':'V1'} | 400, lỗi ở 'version' (trùng, không phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
| U318-BB-05 | version: P4 | như trên | {'version':'a/b'} | 400 'Schedule versions cannot contain slashes or be “.” or “..”.' | Đúng như kết quả mong đợi | Pass |
| U318-BB-06 | freeze: P2 | Mock freeze_schedule ném ScheduleReleaseError (race) | {'version':'v3'} | 400 {'version': ['This schedule version was already released.']} | Đúng như kết quả mong đợi | Pass |
