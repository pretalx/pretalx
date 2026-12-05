# U308 · `ReviewScoreCategory.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/review.py` (dòng 60–65)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U308_ReviewScoreCategory_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_independent | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| _state.adding | P1: True (mới); P2: False (đã lưu) | - | không có biên số – chỉ phân hoạch |
| category non-independent khác trong event | P1: còn >=1 | P2: không còn | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U308-BB-01 | is_independent: P1; _state.adding: P2 | category đã lưu, không còn category nào khác | is_independent=False; clean() | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U308-BB-02 | is_independent: P2; _state.adding: P1 | category mới, event không category khác | is_independent=True; clean() | Không lỗi (bỏ qua kiểm tra khi tạo mới) | Đúng như kết quả mong đợi | Pass |
| U308-BB-03 | is_independent: P2; _state.adding: P2; category non-independent khác: P1 | C1 đã lưu, C2 non-independent | C1.is_independent=True; clean() | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U308-BB-04 | category non-independent khác: P2 | C1 đã lưu là category non-independent duy nhất | C1.is_independent=True; clean() | ValidationError 'You need to keep at least one non-independent score category!' | Đúng như kết quả mong đợi | Pass |
