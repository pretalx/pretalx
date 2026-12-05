# U270 · `DateTimeField.to_python` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 377–386)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U270_DateTimeField_to_python.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U270-BB-06 | Biên | biên trên: max | như trên | '9999-12-31 18:59:59' | trả datetime aware (UTC 9999-12-31 23:59:59) | Đúng như kết quả mong đợi | Pass |
| U270-BB-07 | Biên | biên dưới: min | như trên | '0001-01-01 01:00:00' | trả datetime aware (Europe/Berlin năm 0001 dùng giờ địa phương LMT +0:53:28, nên giá trị UTC là 0001-01-01 00:06:32) | Đúng như kết quả mong đợi | Pass |
| U270-BB-08 | Cận biên | biên trên: max-1 | timezone.activate('America/New_York') | '9999-12-31 18:59:58' | trả datetime aware, không lỗi | Đúng như kết quả mong đợi | Pass |
| U270-BB-09 | Cận biên | thời điểm biên trên: P2 – max+1=19:00:00 | như trên | '9999-12-31 19:00:00' | ValidationError 'Enter a valid date/time.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U270-BB-10 | Cận biên | thời điểm biên dưới: P2 – min-1=00:53:27 (Europe/Berlin năm 0001 lệch UTC +0:53:28) | timezone.activate('Europe/Berlin') | '0001-01-01 00:53:27' | ValidationError 'Enter a valid date/time.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U270-BB-11 | Cận biên | biên dưới: min+1 | như trên | '0001-01-01 01:00:01' | trả datetime aware | Đúng như kết quả mong đợi | Pass |
