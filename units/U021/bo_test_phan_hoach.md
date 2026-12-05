# U021 · `ApiPermission._has_permission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/permissions.py` (dòng 29–85)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U021_ApiPermission__has_permission.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.auth (token) | P1: None (đăng nhập session); P2: token hợp lệ |  | không có biên số – chỉ phân hoạch |
| token.all_events / event ∈ token.limit_events | P1: all_events=True; P2: all_events=False và event ∈ limit_events | P3: all_events=False và event ∉ limit_events | không có biên số – chỉ phân hoạch |
| is_only_reviewer & can_view_speaker_names | P1: không chỉ là reviewer; P2: chỉ reviewer và được xem tên speaker | P3: chỉ reviewer và KHÔNG được xem tên speaker | không có biên số – chỉ phân hoạch |
| request.organiser + coverage (khi không có event, token.all_events=False) | P1: total>=1 và uncovered=0 | P2: total=0; P3: uncovered>=1 | total: 0, 1, 2; uncovered: 0, 1 |
| view.endpoint / token.has_endpoint_permission | P1: endpoint None (bỏ qua); P2: có quyền endpoint | P3: không có quyền endpoint | không có biên số – chỉ phân hoạch |
| view.action | P1: 'list'/'retrieve'/'update'...; P2: 'log' (quy về 'retrieve'); P3: action ngoài MODEL_PERMISSION_MAP (vd 'create') |  | không có biên số – chỉ phân hoạch |
| view.detail & obj | P1: detail=False; P2: detail=True, obj có giá trị | P3: detail=True, obj=None (early return True) | không có biên số – chỉ phân hoạch |
| view.permission_map | P1: None/{}; P2: có khóa cho action |  | không có biên số – chỉ phân hoạch |
| request.user.has_perm(...) | P1: True | P2: False | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U021-BB-01 | token: P2; all_events: P1; reviewer: P1; endpoint: P1; action: P1; detail: P1; permission_map: P1; has_perm: P1 | request.event=E; token hợp lệ all_events=True; user orga (không chỉ là reviewer) có quyền list submission; view.queryset model Submission, view không có thuộc tính endpoint, không có permission_map, view.detail=False | request.auth=token, view.action='list', obj=None | Trả về True; không gọi has_endpoint_permission; has_perm gọi với Submission.get_perm('list') và permission_object=E | Đúng như kết quả mong đợi | Pass |
| U021-BB-02 | token: P2; all_events: P2; reviewer: P2; endpoint: P2; action: P2; detail: P2; permission_map: P2; has_perm: P1 | Token all_events=False, limit_events=[E]; token có quyền 'retrieve' (không có 'log') trên endpoint 'submissions'; user chỉ thuộc team reviewer, phase cho phép xem tên speaker, có quyền submission.view_submission trên sub; view.endpoint='submissions', permission_map={'retrieve':'submission.view_submission'} | request.event=E, action='log', view.detail=True, obj=sub | Không bị chặn ở bước token/reviewer; has_endpoint_permission gọi với ('submissions','retrieve'); has_perm('submission.view_submission', sub) → trả về True | Đúng như kết quả mong đợi | Pass |
| U021-BB-03 | token: P1; action: P3; detail: P1; permission_map: P1; has_perm: P1 | Đăng nhập session (không token); request.event=E; user orga có quyền tạo submission; permission_map=None | request.auth=None, action='create', detail=False | Bỏ qua mọi kiểm tra token; MODEL_PERMISSION_MAP không có 'create' → has_perm gọi với Submission.get_perm('create'); trả về True | Đúng như kết quả mong đợi | Pass |
| U021-BB-04 | token: P2; coverage: P1; endpoint: P2; action: P1; has_perm: P1 | request.event=None, request.organiser=O có 2 event E1,E2; token all_events=False, limit_events=[E1,E2], có quyền 'list' trên endpoint; user có quyền | action='list', detail=False | Coverage total=2, uncovered=0 → không bị chặn; has_perm gọi với permission_object=O; trả về True | Đúng như kết quả mong đợi | Pass |
| U021-BB-05 | all_events: P3 | Token all_events=False, limit_events=[event_khác]; user orga có quyền | request.event=E, action='list' | Trả về False (không kiểm tra endpoint/has_perm) | Đúng như kết quả mong đợi | Pass |
| U021-BB-06 | reviewer: P3 | Token all_events=True; user chỉ thuộc team reviewer, phase ẩn tên speaker (can_view_speaker_names=False) | request.event=E, action='list' | Trả về False | Đúng như kết quả mong đợi | Pass |
| U021-BB-07 | endpoint: P3 | Token all_events=True, quyền endpoint 'submissions' chỉ có 'list'; user orga | view.endpoint='submissions', action='destroy' | Trả về False (has_perm không được gọi) | Đúng như kết quả mong đợi | Pass |
| U021-BB-08 | detail: P3 | Token hợp lệ all_events=True, đủ quyền endpoint; request.event=E | view.detail=True, obj=None, action='retrieve' | Trả về True ngay; has_perm KHÔNG được gọi | Đúng như kết quả mong đợi | Pass |
| U021-BB-09 | has_perm: P2 | Đăng nhập session; user không có quyền list submission; request.event=E | request.auth=None, action='list', detail=False | Trả về False | Đúng như kết quả mong đợi | Pass |
