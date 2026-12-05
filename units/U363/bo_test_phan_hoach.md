# U363 · `TrackTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U363_TrackTable___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.get_feature_flag('attendee_signup') | P1: True -> không thêm exclude; P2: False -> thêm 'attendee_signup_required' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U363-BB-01 | event.get_feature_flag('attendee_signup'): P1 | event feature_flags attendee_signup=True; trước đó đã tạo 1 TrackTable với flag False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' không có trong table.exclude (Meta.exclude của lớp không bị mutate); table.exclude là list | Đúng như kết quả mong đợi | Pass |
| U363-BB-02 | event.get_feature_flag('attendee_signup'): P2 | attendee_signup=False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' có trong table.exclude | Đúng như kết quả mong đợi | Pass |
