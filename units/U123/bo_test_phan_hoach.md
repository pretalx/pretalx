# U123 · `QuestionAnswerFilter.filter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 120–136)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U123_QuestionAnswerFilter_filter.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value: phần tử concrete | P1: rỗng; P2: >=1 giá trị | - | không có biên số – chỉ phân hoạch |
| value: sentinel ANSWERED | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| value: sentinel UNANSWERED | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| self.options (câu hỏi có lựa chọn) | P1: True (lọc options__pk); P2: False (lọc answer text) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U123-BB-01 | concrete: P2; ANSWERED: P2; UNANSWERED: P1; self.options: P2 | Q string; S1 answer='yes', S2 answer='', S3 không có answer, S4 answer='no' | value=['no', UNANSWERED] | Trả về {S3,S4} (OR) | Đúng như kết quả mong đợi | Pass |
| U123-BB-02 | concrete: P1; ANSWERED: P1; UNANSWERED: P2; self.options: P2 | như trên | value=[ANSWERED] | Trả về {S1,S4} (answer rỗng của S2 không tính) | Đúng như kết quả mong đợi | Pass |
| U123-BB-03 | concrete: P2; ANSWERED: P2; UNANSWERED: P2; self.options: P1 | Q choices option O1,O2; S1 chọn O1, S2 chọn O2, S3 không trả lời | value=[str(O1.pk)] | Trả về {S1} | Đúng như kết quả mong đợi | Pass |
| U123-BB-04 | concrete: P1; ANSWERED: P2; UNANSWERED: P2; self.options: P2 | Q string; S1, S2, S3 | value=[] | Q() rỗng -> trả về toàn bộ qs {S1,S2,S3} | Đúng như kết quả mong đợi | Pass |
