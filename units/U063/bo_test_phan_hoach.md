# U063 · `AsyncFileDownloadMixin._check_task_status` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 587–630)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U063_AsyncFileDownloadMixin__check_task_status.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, request, async_id] → result.ready() | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, request, async_id] → result.successful() | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| Input [self, request, async_id] → result.result (id CachedFile) | P1: UUID của CachedFile có file & đúng session | P2: None/rỗng; P3: chuỗi không phải UUID; P4: CachedFile không có file; P5: sai session | không có biên số – chỉ phân hoạch |
| Header HX-Request | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U063-BB-01 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P1; Header HX-Request: P1 | Mock AsyncResult ready=True, successful=True, result=<uuid> CachedFile có file, đúng session | GET ?async_id=t1, HX-Request: true | render 'orga/includes/async_download.html#success' với context async_id='t1', download_url='<request.path>?cached_file=<uuid>' | Đúng như kết quả mong đợi | Pass |
| U063-BB-02 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P1; Header HX-Request: P2 | ready=True, successful=True, result=<uuid> CachedFile hợp lệ | GET ?async_id=t1 | Trả FileResponse attachment của CachedFile | Đúng như kết quả mong đợi | Pass |
| U063-BB-03 | result.ready(): P2; Header HX-Request: P1 | Mock AsyncResult ready=False; get_async_download_context trả {'title':'X'} | GET ?async_id=t1, HX-Request: true | render 'orga/includes/async_download.html#waiting-spinner' với context async_id='t1', title='X' | Đúng như kết quả mong đợi | Pass |
| U063-BB-04 | result.ready(): P2; Header HX-Request: P2 | ready=False | GET ?async_id=t1 | render get_async_waiting_template() ('orga/includes/async_download_waiting.html') status 200, context async_id='t1' | Đúng như kết quả mong đợi | Pass |
| U063-BB-05 | result.ready(): P1; result.successful(): P2; Header HX-Request: P1 | ready=True, successful=False | GET ?async_id=t1, HX-Request: true | render 'orga/includes/async_download.html#error' với context back_url=get_error_redirect_url() | Đúng như kết quả mong đợi | Pass |
| U063-BB-06 | result.ready(): P1; result.successful(): P2; Header HX-Request: P2 | ready=True, successful=False | GET ?async_id=t1 | messages.error 'Export failed. Please try again.'; redirect get_error_redirect_url() | Đúng như kết quả mong đợi | Pass |
| U063-BB-07 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P2; Header HX-Request: P2 | ready=True, successful=True, result=None | GET ?async_id=t1 | is_successful=False -> messages.error 'Export failed. Please try again.' và redirect error url | Đúng như kết quả mong đợi | Pass |
| U063-BB-08 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P3; Header HX-Request: P2 | ready=True, successful=True, result='not-a-uuid' | GET ?async_id=t1 | ValidationError được bắt; messages.error 'Export failed. Please try again.' và redirect error url | Đúng như kết quả mong đợi | Pass |
| U063-BB-09 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P4; Header HX-Request: P2 | ready=True, successful=True, result=<uuid> CachedFile tồn tại nhưng file rỗng | GET ?async_id=t1 | messages.error 'Export failed. Please try again.' và redirect error url | Đúng như kết quả mong đợi | Pass |
| U063-BB-10 | result.ready(): P1; result.successful(): P1; result.result (id CachedFile): P5; Header HX-Request: P1 | ready=True, successful=True, result=<uuid> CachedFile thuộc session khác | GET ?async_id=t1, HX-Request: true | render 'orga/includes/async_download.html#error' (không có download_url) | Đúng như kết quả mong đợi | Pass |
