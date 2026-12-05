# U235 · `task_generate_thumbnails` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tasks.py` (dòng 34–51)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U235_task_generate_thumbnails.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| get_image_for_model | P1: có ảnh | P2: None → return | không có biên số – chỉ phân hoạch |
| create_thumbnail theo size | P1: thành công cho mọi size | P2: OSError/SyntaxError/ValueError ở 1 size → log và tiếp tục; P3: lỗi khác → lan ra | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U235-BB-01 | get_image_for_model: P1; create_thumbnail theo size: P1 | Event có logo; mock create_thumbnail | task_generate_thumbnails(model='Event', pk=1, field='logo') | create_thumbnail gọi 2 lần: (logo,'tiny') và (logo,'default') | Đúng như kết quả mong đợi | Pass |
| U235-BB-02 | get_image_for_model: P2 | pk không tồn tại | task_generate_thumbnails(model='Event', pk=999, field='logo') | Trả về None; create_thumbnail không được gọi | Đúng như kết quả mong đợi | Pass |
| U235-BB-03 | create_thumbnail theo size: P2 | create_thumbnail ném ValueError với 'tiny' | task_generate_thumbnails(model='Event', pk=1, field='logo') | Log 'Could not regenerate tiny thumbnail for ...'; vẫn gọi với 'default'; không ném ra | Đúng như kết quả mong đợi | Pass |
| U235-BB-04 | create_thumbnail theo size: P3 | create_thumbnail ném KeyError | task_generate_thumbnails(model='Event', pk=1, field='logo') | KeyError lan ra | Đúng như kết quả mong đợi | Pass |
