# U203 · `RequestRequire.validate_field_length` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/forms.py` (dòng 184–195)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U203_RequestRequire_validate_field_length.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U203-BB-08 | Biên | độ dài value (count_length): P1 (biên len=min=10) | - | value='a'*10, min=10, max=20, chars | Không ném lỗi (trả None) | Đúng như kết quả mong đợi | Pass |
| U203-BB-09 | Biên | độ dài value (count_length): P1 (biên len=max=20) | - | value='a'*20, min=10, max=20, chars | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U203-BB-10 | Cận biên | độ dài value (count_length): P2 (cận biên len=min-1=9) | - | value='a'*9, min=10, max=20, count_in='chars' | ValidationError 'Please write between 10 and 20 characters. You wrote 9 characters.' | Đúng như kết quả mong đợi | Pass |
| U203-BB-11 | Cận biên | độ dài value (count_length): P1 (cận biên len=min+1=11) | - | value='a'*11, min=10, max=20, chars | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U203-BB-12 | Cận biên | độ dài value (count_length): P1 (cận biên len=max-1=19) | - | value='a'*19, min=10, max=20, chars | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U203-BB-13 | Cận biên | độ dài value (count_length): P3 (cận biên len=max+1=21) | - | value='a'*21, min=10, max=20, count_in='chars' | ValidationError 'Please write between 10 and 20 characters. You wrote 21 characters.' | Đúng như kết quả mong đợi | Pass |
