# U352 · `BaseRichMailTextPlaceholder.explanation` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 196–197)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U352_BaseRichMailTextPlaceholder_explanation.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _explanation | P1: None/'' → ''; P2: chuỗi/lazy string có nội dung | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U352-BB-01 | _explanation: P1 (None) | placeholder tạo với explanation=None | ph.explanation | '' | Đúng như kết quả mong đợi | Pass |
| U352-BB-02 | _explanation: P2 | explanation='Tên sự kiện' | ph.explanation | 'Tên sự kiện' | Đúng như kết quả mong đợi | Pass |
