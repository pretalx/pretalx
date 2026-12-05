# U210 · `task_process_image` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tasks.py` (dòng 18–30)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U210_task_process_image.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| get_image_for_model | P1: trả file ảnh | P2: None/rỗng (model không hỗ trợ, pk không tồn tại, field trống) → return | không có biên số – chỉ phân hoạch |
| name | P1: None → xử lý; P2: trùng image.name → xử lý | P3: khác image.name (file đã thay) → bỏ qua | không có biên số – chỉ phân hoạch |
| process_image | P1: thành công | P2: ném OSError/SyntaxError/ValueError → log; P3: ném lỗi khác → lan ra | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U210-BB-01 | get_image_for_model: P1; name: P1; process_image: P1 | Event pk=1 có logo; mock process_image | task_process_image(model='Event', pk=1, field='logo', generate_thumbnail=True) | process_image(image=event.logo, generate_thumbnail=True) gọi 1 lần trong scopes_disabled | Đúng như kết quả mong đợi | Pass |
| U210-BB-02 | get_image_for_model: P1; name: P2; process_image: P1 | logo.name='event/a.png'; mock process_image | task_process_image(model='Event', pk=1, field='logo', generate_thumbnail=False, name='event/a.png') | process_image được gọi | Đúng như kết quả mong đợi | Pass |
| U210-BB-03 | get_image_for_model: P2 | model='Room' (không hỗ trợ) | task_process_image(model='Room', pk=1, field='image', generate_thumbnail=False) | Trả về None; process_image không được gọi | Đúng như kết quả mong đợi | Pass |
| U210-BB-04 | name: P3 | logo.name='event/b.png' | task_process_image(model='Event', pk=1, field='logo', generate_thumbnail=False, name='event/a.png') | Trả về None; process_image không được gọi | Đúng như kết quả mong đợi | Pass |
| U210-BB-05 | process_image: P2 | mock process_image ném OSError | task_process_image(model='Event', pk=1, field='logo', generate_thumbnail=False) | Không ném ra; logger.exception 'Could not process image %s' với image.path | Đúng như kết quả mong đợi | Pass |
| U210-BB-06 | process_image: P3 | mock process_image ném RuntimeError | task_process_image(model='Event', pk=1, field='logo', generate_thumbnail=False) | RuntimeError lan ra ngoài task | Đúng như kết quả mong đợi | Pass |
