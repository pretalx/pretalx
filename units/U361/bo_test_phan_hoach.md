# U361 · `SubmitterAccessCodeTable.render_maximum_uses` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 77–78)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U361_SubmitterAccessCodeTable_render_maximum_uses.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| record.maximum_uses | P1: số nguyên >=1 -> trả số | P2: None hoặc 0 -> '∞' | 0 (min-1), 1 (min), 2 (min+1), 10 (nom) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U361-BB-01 | record.maximum_uses: P1 | maximum_uses=10 | render_maximum_uses(record) | 10 | Đúng như kết quả mong đợi | Pass |
| U361-BB-02 | record.maximum_uses: P2 | access code maximum_uses=None | render_maximum_uses(record) | '∞' | Đúng như kết quả mong đợi | Pass |
