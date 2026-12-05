# U286 · `SubmissionValuesMixin._anonymisable` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 131–134)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U286_SubmissionValuesMixin__anonymisable.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.can_view_speakers | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| record.is_anonymised | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| attribute | P1: thuộc tính tồn tại ('title','abstract') | P2: không tồn tại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U286-BB-01 | self.can_view_speakers: P2; record.is_anonymised: P1; attribute: P1 | submission title 'Real', anonymised_data {'title':'Anon'}; can_view_speakers=False | _anonymisable(record,'title') | 'Anon' (gọi record.get_anonymised('title')) | Đúng như kết quả mong đợi | Pass |
| U286-BB-02 | self.can_view_speakers: P1; record.is_anonymised: P2 | submission không ẩn danh, title 'Real'; can_view_speakers=True | _anonymisable(record,'title') | 'Real' | Đúng như kết quả mong đợi | Pass |
| U286-BB-03 | attribute: P2 | can_view_speakers=True | _anonymisable(record,'not_exist') | AttributeError | Đúng như kết quả mong đợi | Pass |
