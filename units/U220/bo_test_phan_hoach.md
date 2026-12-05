# U220 · `search_submissions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 91–116)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U220_search_submissions.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| query | P2: chuỗi không rỗng | P1: None / '' | không có biên số – chỉ phân hoạch |
| fulltext | P1: False (code,title); P2: True (+description,abstract,notes,internal_notes) | - | không có biên số – chỉ phân hoạch |
| can_view_speakers | P1: True (tìm cả tên speaker, không email); P2: False (tìm ẩn danh) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U220-BB-01 | query: P2; fulltext: P1; can_view_speakers: P1 | S1 title='Django tips', S2 code='ABCDEF', S3 có speaker tên 'Alice' | query='alice', fulltext=False, can_view_speakers=True | Trả về {S3} (tìm theo tên speaker, icontains không phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
| U220-BB-02 | query: P2; fulltext: P2; can_view_speakers: P2 | S4 abstract chứa 'kubernetes', title không chứa; S4 không bị ẩn danh | query='kubernetes', fulltext=True, can_view_speakers=False | Trả về {S4} (fulltext mở rộng sang abstract, tìm qua _anonymised_search) | Đúng như kết quả mong đợi | Pass |
| U220-BB-03 | query: P2; fulltext: P1; can_view_speakers: P2 | S5 title='Secret X', anonymised={'_anonymised':True,'title':'Redacted'} | query='Secret', can_view_speakers=False | Không trả về S5; query='Redacted' trả về S5 | Đúng như kết quả mong đợi | Pass |
| U220-BB-04 | query: P1 | qs có 3 submission | query='' (và None) | Trả về qs nguyên vẹn (3 bản ghi) | Đúng như kết quả mong đợi | Pass |
