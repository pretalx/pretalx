# U226 · `TiebreakerOrderingFilter.get_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/filters/ordering.py` (dòng 11–18)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U226_TiebreakerOrderingFilter_get_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ordering (kết quả super().get_ordering từ ?ordering= / view.ordering) | P1: None hoặc rỗng; P2: list không chứa pk/id; P3: list chứa 'pk' hoặc '-pk'; P4: list chứa tên pk 'id'/'-id' | (không có – field ordering không hợp lệ đã bị lớp cha loại bỏ) | số phần tử: 0, 1, 2 |
| queryset.model._meta.pk (name/attname) | P1: pk tên 'id' (attname 'id'); P2: pk là OneToOne, name 'user' attname 'user_id' |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U226-BB-01 | ordering: P1; pk: P1 | view.ordering=None; request không có ?ordering; model Submission (pk name/attname 'id') | queryset=Submission.objects.all() | Trả về ['pk'] | Đúng như kết quả mong đợi | Pass |
| U226-BB-02 | ordering: P2; pk: P1 | Model Submission; ordering_fields chứa title, created | ?ordering=title,-created | Trả về ['title', '-created', 'pk'] | Đúng như kết quả mong đợi | Pass |
| U226-BB-03 | ordering: P3; pk: P1 | Model Submission; ordering_fields chứa pk | ?ordering=-pk | Trả về ['-pk'] (không thêm 'pk' lần nữa) | Đúng như kết quả mong đợi | Pass |
| U226-BB-04 | ordering: P4; pk: P2 | Model có pk OneToOne name 'user', attname 'user_id'; ordering_fields chứa user | ?ordering=-user | Trả về ['-user'] (lstrip('-') nhận ra tên pk 'user', không thêm 'pk') | Đúng như kết quả mong đợi | Pass |
