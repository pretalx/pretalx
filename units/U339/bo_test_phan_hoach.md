# U339 · `TableFilterSet.filtered_count` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 602–605)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U339_TableFilterSet_filtered_count.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _filtered_qs | P1: None (chưa gọi filter); P2: queryset | - | count: 0, 1, nom=5 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U339-BB-01 | _filtered_qs: P1 | TableFilterSet chưa gọi filter() | filterset.filtered_count | 0 | Đúng như kết quả mong đợi | Pass |
| U339-BB-02 | _filtered_qs: P2 | 5 bản ghi khớp | filterset.filtered_count | 5; gọi lần 2 không query lại (cached) | Đúng như kết quả mong đợi | Pass |
