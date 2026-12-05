# U184 · `TableExportForm._get_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 163–170)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U184_TableExportForm__get_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| data['ordering'] (bound) | P1: có key; P2: không có key | - | số phần tử: 0, 1, nom=2, 5, 6 |
| instance.pk / instance.ordering | P1: pk có, ordering list; P2: pk có, ordering None | - | không có biên số – chỉ phân hoạch |
| initial['ordering'] | P1: list; P2: không có/None | - | không có biên số – chỉ phân hoạch |
| giá trị từng trường ordering | P1: cột sortable 'title'/'-title' | P2: cột không sortable/không tồn tại; P3: trùng cột ('title','-title'); P4: chuỗi rỗng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U184-BB-01 | data['ordering']: P1; giá trị từng trường ordering: P1 | bound, table có cột sortable title,state | ordering=['-title','state'] | ['-title','state'] | Đúng như kết quả mong đợi | Pass |
| U184-BB-02 | data['ordering']: P2; instance.pk / instance.ordering: P1 | bound, data không có key 'ordering'; instance.pk=1, instance.ordering=['-state']; cột state sortable | data={'serializer':'csv'} | ['-state'] (lấy từ instance đã lưu) | Đúng như kết quả mong đợi | Pass |
| U184-BB-03 | instance.pk / instance.ordering: P2 | unbound, instance.pk=1, ordering=None | form._get_ordering() (gọi qua __init__) | [] | Đúng như kết quả mong đợi | Pass |
| U184-BB-04 | initial['ordering']: P1 | unbound, instance mới | initial={'ordering':['title']} | ['title'] | Đúng như kết quả mong đợi | Pass |
| U184-BB-05 | initial['ordering']: P2 | unbound, instance mới, initial={} | form._get_ordering() (gọi qua __init__) | [] | Đúng như kết quả mong đợi | Pass |
| U184-BB-06 | giá trị từng trường ordering: P2 | bound, table có cột sortable title; 'actions' không sortable | ordering=['title','unknown','actions'] | ['title'] (cột không sortable/không tồn tại bị loại) | Đúng như kết quả mong đợi | Pass |
| U184-BB-07 | giá trị từng trường ordering: P3 | bound, table có cột sortable title | ordering=['title','-title'] | ['title'] (cột trùng bị loại) | Đúng như kết quả mong đợi | Pass |
| U184-BB-08 | giá trị từng trường ordering: P4 | bound, table có cột sortable title | ordering=['title',''] | ['title'] (chuỗi rỗng bị loại) | Đúng như kết quả mong đợi | Pass |
