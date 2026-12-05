# U224 · `is_agenda_visible` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/rules.py` (dòng 39–46)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U224_is_agenda_visible.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.event | P1: Event hợp lệ | P2: None | không có biên số – chỉ phân hoạch |
| event.is_public | P1: True | P2: False | không có biên số – chỉ phân hoạch |
| feature flag show_schedule | P1: True | P2: False | không có biên số – chỉ phân hoạch |
| event.current_schedule | P1: có schedule đã phát hành | P2: None | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U224-BB-01 | event.event: P1; event.is_public: P1; feature flag show_schedule: P1; event.current_schedule: P1 | event public, show_schedule=True, đã release schedule v1 | user=AnonymousUser, obj=event | Trả về True (kiểu bool) | Đúng như kết quả mong đợi | Pass |
| U224-BB-02 | event.event: P2 | obj là đối tượng có .event=None | obj.event=None | Trả về False | Đúng như kết quả mong đợi | Pass |
| U224-BB-03 | event.is_public: P2 | event.is_public=False, show_schedule=True, có current_schedule | obj=event | Trả về False | Đúng như kết quả mong đợi | Pass |
| U224-BB-04 | feature flag show_schedule: P2 | event public, feature_flags show_schedule=False, có current_schedule | obj=event | Trả về False | Đúng như kết quả mong đợi | Pass |
| U224-BB-05 | event.current_schedule: P2 | event public, show_schedule=True, chưa release schedule nào | obj=event | Trả về False | Đúng như kết quả mong đợi | Pass |
