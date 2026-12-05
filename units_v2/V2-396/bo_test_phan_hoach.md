# V2-396 · `Submission.signup_places_left` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 724–728)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_396_Submission_signup_places_left.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.effective_signup_capacity` | P1: `None` (không giới hạn); P2: `int >= 0` với `capacity > confirmed_signup_count`; P3: `int >= 0` với `capacity <= confirmed_signup_count` | | `capacity = 0`, `capacity = 1` |
| `self.confirmed_signup_count` | P1: `< capacity` (còn chỗ); P2: `== capacity` (vừa đủ); P3: `> capacity` (vượt sức chứa) | | `count = capacity - 1`, `count = capacity`, `count = capacity + 1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-396-BB-01 | `effective_signup_capacity`: P1 | — | `effective_signup_capacity=None`, `confirmed_signup_count=5` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-02 | `effective_signup_capacity`: P2; `confirmed_signup_count`: P1 | — | `effective_signup_capacity=20`, `confirmed_signup_count=7` | `13` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-03 | `effective_signup_capacity`: P3; `confirmed_signup_count`: P2 | — | `effective_signup_capacity=10`, `confirmed_signup_count=10` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-04 | `effective_signup_capacity`: P3; `confirmed_signup_count`: P3 | — | `effective_signup_capacity=10`, `confirmed_signup_count=15` | `0` | Đúng như kết quả mong đợi | Pass |
