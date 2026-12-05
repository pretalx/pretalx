# U164 · `AsyncTaskProgressMixin._check_task_progress` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 719–748)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U164_AsyncTaskProgressMixin__check_task_progress.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, request] → result.ready() | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, request] → result.successful() | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, request] → result.state & result.info | P1: 'PROGRESS' & dict; P2: 'PROGRESS' & không phải dict; P3: state khác (PENDING) | - | không có biên số – chỉ phân hoạch |
| Header HX-Request | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U164-BB-01 | result.ready(): P1; result.successful(): P1; Header HX-Request: P2 | Mock result ready=True, successful=True, result=42; get_task_success_url(42)='/ok/' | GET ?async_id=t1 | handle_task_success gọi -> messages.success 'The task has been completed.'; redirect 302 '/ok/' | Đúng như kết quả mong đợi | Pass |
| U164-BB-02 | result.ready(): P1; result.successful(): P2; Header HX-Request: P1 | ready=True, successful=False; get_task_error_url()='/err/' | GET ?async_id=t1, HX-Request: true | messages.error 'An error occurred. Please try again.'; trả HttpResponse status 286 với header HX-Redirect='/err/' | Đúng như kết quả mong đợi | Pass |
| U164-BB-03 | result.ready(): P2; result.state & result.info: P1; Header HX-Request: P1 | ready=False, state='PROGRESS', info={'current':3,'total':10}; get_task_error_url()='/err/' | GET ?async_id=t1, HX-Request: true | render 'orga/includes/async_progress.html#progress' với context async_id='t1', back_url='/err/', async_task_title='Processing', current=3, total=10 | Đúng như kết quả mong đợi | Pass |
| U164-BB-04 | result.ready(): P2; result.state & result.info: P2; Header HX-Request: P2 | ready=False, state='PROGRESS', info='text' | GET ?async_id=t1 | render get_task_progress_template() ('orga/includes/async_task_waiting.html'); context không có khoá từ info | Đúng như kết quả mong đợi | Pass |
| U164-BB-05 | result.ready(): P2; result.state & result.info: P3; Header HX-Request: P2 | ready=False, state='PENDING' | GET ?async_id=t1 | render 'orga/includes/async_task_waiting.html' status 200 với async_id, back_url, async_task_title | Đúng như kết quả mong đợi | Pass |
