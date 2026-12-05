# U340 · `title_segment` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/page_title.py` (dòng 10–13)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U340_title_segment.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (sau strip, bỏ hậu tố '::') | P1: còn nội dung → 'value :: '; P2: rỗng → '' | P3: None → AttributeError | độ dài sau xử lý: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U340-BB-01 | value (sau strip, bỏ hậu tố '::'): P1 | - | value='Talks' | Trả về 'Talks :: ' | Đúng như kết quả mong đợi | Pass |
| U340-BB-02 | value (sau strip, bỏ hậu tố '::'): P1 (có hậu tố) | - | value='  Talks ::  ' | Trả về 'Talks :: ' | Đúng như kết quả mong đợi | Pass |
| U340-BB-03 | value (sau strip, bỏ hậu tố '::'): P1 ('::' ở giữa) | - | value='a::b' | Trả về 'a::b :: ' (chỉ bỏ hậu tố) | Đúng như kết quả mong đợi | Pass |
| U340-BB-04 | value (sau strip, bỏ hậu tố '::'): P2 | - | value='  ::  ' | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U340-BB-05 | value (sau strip, bỏ hậu tố '::'): P3 | - | value=None | AttributeError | Đúng như kết quả mong đợi | Pass |
