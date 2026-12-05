# U066 · `create_submission` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 36–103)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U066_create_submission.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U066-BB-06 | Biên | tags: 0 (P1) | submission mới state=submitted | tags=() | submission.tags rỗng (tags.set không được gọi) | Đúng như kết quả mong đợi | Pass |
| U066-BB-07 | Biên | speakers: 1 (P2) | submission mới state=submitted; user A | speakers=[A] | 1 SpeakerRole (A) được tạo; không có log speakers.add riêng | Đúng như kết quả mong đợi | Pass |
| U066-BB-08 | Cận biên | tags: 1 (P2) | event có tag T1 | tags=[T1] | submission.tags = {T1} | Đúng như kết quả mong đợi | Pass |
| U066-BB-09 | Cận biên | speakers: 2 (P2) | user A, B | speakers=[A,B] | 2 SpeakerRole được tạo (A, B) trên submission; không có log 'speakers.add' riêng | Đúng như kết quả mong đợi | Pass |
