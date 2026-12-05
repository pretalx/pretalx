# U009 · `SubmitWizard.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/wizard.py` (dòng 51–112)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U009_SubmitWizard_dispatch.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET access_code | P1: thiếu; P2: mã tồn tại & is_valid | P3: mã không tồn tại; P4: mã tồn tại nhưng không valid | không có biên số – chỉ phân hoạch |
| cfp.is_open_without_access_code | P1: True | P2: False (và không có code hợp lệ) → redirect | không có biên số – chỉ phân hoạch |
| submission_limit_message | P1: None | P2: có → redirect user_submissions | không có biên số – chỉ phân hoạch |
| kwargs['step'] | P1: step áp dụng hợp lệ (đầu, giữa) | P2: step không tồn tại; P3: step không áp dụng | không có biên số – chỉ phân hoạch |
| request.method | P1: GET; P2: POST | P3: PUT (http_method_not_allowed) | không có biên số – chỉ phân hoạch |
| lưu nháp (POST action=draft hoặc step user & ?draft=1) | P1: có, step hợp lệ; P2: có, step không hợp lệ; P3: không | - | không có biên số – chỉ phân hoạch |
| bước tiếp theo áp dụng / is_completed | P1: còn bước tiếp; P2: bước cuối & hoàn thành → done() | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U009-BB-01 | GET access_code: P1; cfp.is_open_without_access_code: P1; submission_limit_message: P1; kwargs['step']: P1; request.method: P1 | CfP mở, user chưa vượt giới hạn | GET /submit/<tmpid>/info/ | request.access_code None; trả về response của step.get (200); _csp_update gán nếu step có | Đúng như kết quả mong đợi | Pass |
| U009-BB-02 | GET access_code: P2; cfp.is_open_without_access_code: P1; submission_limit_message: P1; kwargs['step']: P1; request.method: P2; lưu nháp (POST action=draft hoặc step user & ?draft=1): P1 | CfP mở, code 'VIP' tồn tại & valid; dữ liệu info hợp lệ | POST step info ?access_code=vip, action=draft | request.access_code = code VIP; gọi self.done(request, draft=True, steps=[các step trước + step hiện tại + user]) | Đúng như kết quả mong đợi | Pass |
| U009-BB-03 | GET access_code: P1; cfp.is_open_without_access_code: P1; submission_limit_message: P1; kwargs['step']: P1; request.method: P2; lưu nháp (POST action=draft hoặc step user & ?draft=1): P2 | CfP mở; step info thiếu title (form không hợp lệ) | POST step info action=draft | Trả về result của handler (form có lỗi), không gọi done | Đúng như kết quả mong đợi | Pass |
| U009-BB-04 | GET access_code: P1; cfp.is_open_without_access_code: P1; submission_limit_message: P1; kwargs['step']: P1; request.method: P2; lưu nháp (POST action=draft hoặc step user & ?draft=1): P3; bước tiếp theo áp dụng / is_completed: P1 | CfP mở; step info hợp lệ, còn bước sau | POST step info action=submit | Trả về result của step.post (redirect sang bước kế) | Đúng như kết quả mong đợi | Pass |
| U009-BB-05 | GET access_code: P1; cfp.is_open_without_access_code: P1; submission_limit_message: P1; kwargs['step']: P1; request.method: P2; lưu nháp (POST action=draft hoặc step user & ?draft=1): P3; bước tiếp theo áp dụng / is_completed: P2 | CfP mở; bước cuối hợp lệ, mọi bước hoàn thành | POST bước cuối (không action draft) | Gọi self.done(request) (không draft) | Đúng như kết quả mong đợi | Pass |
| U009-BB-06 | GET access_code: P3 | CfP mở | GET step info ?access_code=zzz | request.access_code None; vẫn render step (CfP mở) 200 | Đúng như kết quả mong đợi | Pass |
| U009-BB-07 | GET access_code: P4 | CfP mở, code 'OLD' tồn tại nhưng hết hạn | GET step info ?access_code=OLD | request.access_code None; vẫn render step 200 (vì CfP mở) | Đúng như kết quả mong đợi | Pass |
| U009-BB-08 | cfp.is_open_without_access_code: P2 | CfP đã đóng, không có access_code | GET /submit/<tmpid>/info/ | messages.error 'Proposals are closed'; redirect cfp:event.start | Đúng như kết quả mong đợi | Pass |
| U009-BB-09 | submission_limit_message: P2 | CfP mở, submission_limit=1, user đã có 1 | GET step info | messages.error giới hạn; redirect event.urls.user_submissions | Đúng như kết quả mong đợi | Pass |
| U009-BB-10 | kwargs['step']: P2 | CfP mở, step cuối flow áp dụng | GET step 'khongton' | Ném Http404 (step cuối bị đánh dấu is_before) | Đúng như kết quả mong đợi | Pass |
| U009-BB-11 | kwargs['step']: P3 | CfP mở; step 'questions' không áp dụng (không có câu hỏi), step cuối flow áp dụng | GET step 'questions' | Ném Http404 (vòng lặp bỏ qua questions, step cuối bị đánh dấu is_before) | Đúng như kết quả mong đợi | Pass |
| U009-BB-12 | kwargs['step']: P2 | CfP mở; step cuối trong flow không áp dụng (vd step plugin cuối có is_applicable False) | GET step 'khongton' | Mong đợi Http404 [NGHI LỖI: khi step cuối trong flow không áp dụng, biến step giữ step không áp dụng đó (không có is_before) nên không 404 mà render step không áp dụng] | XFAIL (NGHI LỖI: step cuối không áp dụng giữ trong biến step (không is_before) nên không 404) | XFAIL |
| U009-BB-13 | request.method: P3 | CfP mở | PUT step info | Trả về http_method_not_allowed (405) | Đúng như kết quả mong đợi | Pass |
