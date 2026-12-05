# U392 · `propagate_default_duration` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission_type.py` (dòng 9–13)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U392_propagate_default_duration.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U392-BB-03 | Biên | số submission null: 0 | type ST có 1 submission duration=45 | submission_type=ST | Không gọi update_duration; slot không đổi | Đúng như kết quả mong đợi | Pass |
| U392-BB-04 | Cận biên | số submission null: 1 | S1 duration=None, S2 duration=20 (đều có slot) | submission_type=ST | Chỉ S1 được cập nhật; slot S2 không đổi | Đúng như kết quả mong đợi | Pass |
