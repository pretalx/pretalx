# U232 · `drop_sensitive_keys` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 29–36)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U232_drop_sensitive_keys.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U232-BB-05 | Biên | độ sâu lồng: độ sâu 0 (dict phẳng); khóa: P2 | - | data={'name':'A','password':'x'} | Trả về {'name':'A'} | Đúng như kết quả mong đợi | Pass |
| U232-BB-06 | Cận biên | độ sâu lồng: độ sâu 1 | - | data={'mail':{'password':'x','host':'h'}} | Trả về {'mail':{'host':'h'}} | Đúng như kết quả mong đợi | Pass |
| U232-BB-07 | Cận biên | độ sâu lồng: độ sâu 2 | - | data={'a':{'b':{'secret':1,'c':2}}} | Trả về {'a':{'b':{'c':2}}} | Đúng như kết quả mong đợi | Pass |
