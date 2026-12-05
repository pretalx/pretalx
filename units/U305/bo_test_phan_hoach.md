# U305 · `submission_state_facets` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U305_submission_state_facets.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| usable_states | P1: None/[] (không lọc); P2: danh sách trạng thái | - | số phần tử: 0, 1, nhiều |
| pending_state các submission | P1: null; P2: có giá trị | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U305-BB-01 | usable_states: P1; pending_state: P2 | event: 2 submitted (1 pending_state=accepted), 1 rejected | usable_states=None | Trả về {'submitted':2,'rejected':1,'pending_state__accepted':1} | Đúng như kết quả mong đợi | Pass |
| U305-BB-02 | usable_states: P2; pending_state: P1 | event: 2 submission submitted, 1 rejected; tất cả pending_state=null | usable_states=['submitted','rejected'] | Trả về {'submitted':2,'rejected':1}; không có key pending_state__* | Đúng như kết quả mong đợi | Pass |
