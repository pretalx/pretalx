# U273 · `_score_prefix` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/receivers.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U273_score_prefix.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| name | P1: bắt đầu 'score_'; P2: bắt đầu 'independent_score_' | P3: không khớp (kể cả '', 'score', 'Score_1') | độ dài so với tiền tố 'score_' (6 ký tự): 'score' (5), 'score_' (6), 'score_1' (7) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U273-BB-01 | name: P1 | - | name='score_12' | Trả về 'score_' | Đúng như kết quả mong đợi | Pass |
| U273-BB-02 | name: P2 | - | name='independent_score_3' | Trả về 'independent_score_' | Đúng như kết quả mong đợi | Pass |
| U273-BB-03 | name: P3 | - | name='Score_1'; name='' | Trả về None cho cả hai | Đúng như kết quả mong đợi | Pass |
