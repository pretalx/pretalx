# U203 · `RequestRequire.validate_field_length` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/forms.py` (dòng 184–195)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U203_RequestRequire_validate_field_length.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| độ dài value (count_length) | P1: min<=len<=max | P2: len<min; P3: len>max | min=10,max=20: 9,10,11,15,19,20,21 |
| min/max | P1: cả hai; P2: chỉ min; P3: chỉ max | - | không có biên số – chỉ phân hoạch |
| count_in | P1: 'chars'; P2: 'words' | P3: khác (KeyError) | không có biên số – chỉ phân hoạch |
| value | P1: chuỗi có khoảng trắng đầu/cuối hoặc \r\n | P2: None (đếm 0) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U203-BB-01 | độ dài value (count_length): P1; min/max: P1; count_in: P1; value: P1 | - | value='  '+'a'*15+'  ', min=10, max=20, count_in='chars' | Đếm 15 (bỏ khoảng trắng đầu/cuối) → không ném lỗi (trả None) | Đúng như kết quả mong đợi | Pass |
| U203-BB-02 | độ dài value (count_length): P1; min/max: P2; count_in: P2; value: P1 | - | value='one two\r\nthree four', min=4, max=None, count_in='words' | Đếm 4 từ → không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U203-BB-03 | độ dài value (count_length): P1; min/max: P3; count_in: P1; value: P1 | - | value='a\r\nb', min=None, max=20, count_in='chars' | \r\n tính 1 ký tự → độ dài 3 → không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U203-BB-04 | độ dài value (count_length): P2; min/max: P2; count_in: P1; value: P1 | - | value='  abc  ', min=4, max=None, count_in='chars' | Đếm 3 → ValidationError 'Please write at least 4 characters. You wrote 3 characters.' | Đúng như kết quả mong đợi | Pass |
| U203-BB-05 | độ dài value (count_length): P3; min/max: P3; count_in: P2; value: P1 | - | value='one two three', min=None, max=2, count_in='words' | ValidationError 'Please write at most 2 words. You wrote 3 words.' | Đúng như kết quả mong đợi | Pass |
| U203-BB-06 | min/max: P2; count_in: P3; value: P1 | - | value='abc', min=5, max=None, count_in='lines' | Mong đợi ValidationError [NGHI LỖI: KeyError khi tra texts/errors với count_in lạ] | XFAIL (NGHI LỖI: KeyError khi tra texts/errors với count_in lạ) | XFAIL |
| U203-BB-07 | min/max: P2; count_in: P1; value: P2 | - | value=None, min=1, max=None, count_in='chars' | ValidationError 'Please write at least 1 characters. You wrote 0 characters.' | Đúng như kết quả mong đợi | Pass |
