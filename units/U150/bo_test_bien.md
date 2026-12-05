# U150 · `PretalxCeleryExceptionReporter.get_extra_intro` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/exceptions.py` (dòng 89–99)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U150-BB-06 | Biên | self.celery_args: P1 / len=2; cargs: P1; ckwargs: P1 | celery_args=(['a','b'], {'x': 1}) | get_extra_intro() | Trả về '\nTask args: a, b\nTask kwargs: {'x': 1}' | Đúng như kết quả mong đợi | Pass |
| U150-BB-07 | Cận biên | self.celery_args: P3 / len=1 | celery_args=(['a'],) | get_extra_intro() | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U150-BB-08 | Cận biên | self.celery_args: P3 / len=3 | celery_args=(['a'], {}, None) | get_extra_intro() | Trả về '' | Đúng như kết quả mong đợi | Pass |
