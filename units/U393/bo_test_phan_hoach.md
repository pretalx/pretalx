# U393 · `question_scope_filters` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 261–287)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U393_question_scope_filters.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context (bound.event) | P1: event.has_active_tracks=True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U393-BB-01 | context: P1 | event có track active T1,T2; types ST1,ST2 | question_scope_filters(context); gọi queryset(bound) của filter 'track' | Trả về list 3 filter 'role' (choices 'accepted','confirmed'), 'track', 'submission_type'; queryset track = event.tracks.all() = {T1,T2} | Đúng như kết quả mong đợi | Pass |
| U393-BB-02 | context: P2 | event không có track active | queryset(bound) của 'track' | Trả về [] | Đúng như kết quả mong đợi | Pass |
