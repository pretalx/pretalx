# U157 · `task_cleanup_file` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tasks.py` (dòng 55–88)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U157_task_cleanup_file.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| model | P1: một trong 'Answer','Cachedfile','Event','Profilepicture','Resource','Speakerinformation','Submission','User' | P2: tên khác/sai hoa thường → return | không có biên số – chỉ phân hoạch |
| Input [model, pk, field, path] → instance theo pk | P1: tồn tại và file.path == path → giữ file; P2: tồn tại nhưng file khác/không có field; P3: không tồn tại | - | không có biên số – chỉ phân hoạch |
| đường dẫn path trên đĩa | P1: tồn tại → xoá | P2: không tồn tại → không làm gì | không có biên số – chỉ phân hoạch |
| default_storage.delete | P1: thành công | P2: OSError → log | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U157-BB-01 | model: P1; instance theo pk: P1 | Event pk=1 logo.path='/media/event/a.png' tồn tại | task_cleanup_file(model='Event', pk=1, field='logo', path='/media/event/a.png') | File không bị xoá (return sớm) | Đúng như kết quả mong đợi | Pass |
| U157-BB-02 | model: P1; instance theo pk: P2; đường dẫn path trên đĩa: P1; default_storage.delete: P1 | Event pk=1 logo hiện là b.png; file a.png còn trên đĩa | task_cleanup_file(model='Event', pk=1, field='logo', path='/media/event/a.png') | default_storage.delete('/media/event/a.png') được gọi | Đúng như kết quả mong đợi | Pass |
| U157-BB-03 | model: P1; instance theo pk: P3; đường dẫn path trên đĩa: P1; default_storage.delete: P1 | Event pk=999 không tồn tại; file tồn tại | task_cleanup_file(model='Event', pk=999, field='logo', path='/media/event/a.png') | File bị xoá | Đúng như kết quả mong đợi | Pass |
| U157-BB-04 | model: P2 | file /media/x.png tồn tại | task_cleanup_file(model='Room', pk=1, field='image', path='/media/x.png') | Không xoá file; trả về None | Đúng như kết quả mong đợi | Pass |
| U157-BB-05 | model: P2 (hoa thường) | file /media/x.png tồn tại | task_cleanup_file(model='CachedFile', pk=1, field='file', path='/media/x.png') | Không xoá file (khóa phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
| U157-BB-06 | đường dẫn path trên đĩa: P2 | instance không tồn tại; file không có trên đĩa | task_cleanup_file(model='Event', pk=999, field='logo', path='/media/none.png') | default_storage.delete không được gọi | Đúng như kết quả mong đợi | Pass |
| U157-BB-07 | default_storage.delete: P2 | instance không tồn tại, file tồn tại; mock default_storage.delete ném OSError | task_cleanup_file(model='Event', pk=999, field='logo', path='/media/event/a.png') | Không ném ra; logger.exception 'Deleting file %s failed.' | Đúng như kết quả mong đợi | Pass |
