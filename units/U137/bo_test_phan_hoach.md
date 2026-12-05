# U137 · `PretalxTable.has_event_permission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 163–171)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U137_PretalxTable_has_event_permission.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| permission | P1: chứa '.' (vd 'event.update_event'); P2: không chứa '.' (vd 'update') | P3: None/'' | không có biên số – chỉ phân hoạch |
| self.event | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| self.user | P1: user đã lưu (pk) | P2: None; P3: AnonymousUser (pk None) | không có biên số – chỉ phân hoạch |
| Meta.model | P1: có get_perm | P2: không có Meta/model; P3: model không có get_perm | không có biên số – chỉ phân hoạch |
| user.has_perm | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U137-BB-01 | permission: P1; self.event: P1; self.user: P1; user.has_perm: P1 | user orga có quyền event.update_event | 'event.update_event' | True (user.has_perm('event.update_event', event)) | Đúng như kết quả mong đợi | Pass |
| U137-BB-02 | permission: P1; user.has_perm: P2 | user reviewer không có quyền | 'event.update_event' | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-03 | permission: P2; Meta.model: P1; user.has_perm: P1 | Meta.model=Submission; Submission.get_perm('update')='submission.update_submission'; user.has_perm được giả lập trả True (rule thật cần đối tượng Submission) | 'update' | True; user.has_perm được gọi với ('submission.update_submission', event) | Đúng như kết quả mong đợi | Pass |
| U137-BB-04 | permission: P3 | - | permission=None | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-05 | self.event: P2 | table.event=None, user orga | 'update' | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-06 | self.user: P2 | user=None | 'update' | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-07 | self.user: P3 | user=AnonymousUser() | 'update' | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-08 | Meta.model: P2 | bảng không có Meta.model | 'update' | False | Đúng như kết quả mong đợi | Pass |
| U137-BB-09 | Meta.model: P3 | Meta.model không có get_perm | 'update' | False | Đúng như kết quả mong đợi | Pass |
