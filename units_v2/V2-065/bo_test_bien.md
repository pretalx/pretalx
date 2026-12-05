# V2-065 · `update_token_events` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/domain/auth_token.py` (dòng 10–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_065_update_token_events.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-065-BB-07 | Biên | all_events=True, len(permitted) == 0 | expires=None | token (all_events=True, permitted=[]) | Token hết hạn (expires=now), gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-08 | Cận biên | all_events=True, len(permitted) == 1 | expires=None | token (all_events=True, permitted=['e1']) | Không hết hạn, không gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-09 | Biên | all_events=False, số sự kiện còn lại sau khi gỡ == 0 | limit_events=['e1'], permitted=[] | token | Gỡ 'e1', token hết hạn, gọi save() | Đúng như kết quả mong đợi | Pass |
| V2-065-BB-10 | Cận biên | all_events=False, số sự kiện còn lại sau khi gỡ == 1 | limit_events=['e1', 'e2'], permitted=['e1'] | token | Gỡ 'e2', còn 'e1', không hết hạn, không gọi save() | Đúng như kết quả mong đợi | Pass |
