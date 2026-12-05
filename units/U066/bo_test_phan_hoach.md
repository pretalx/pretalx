# U066 · `create_submission` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 36–103)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U066_create_submission.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| submission.state | P1: SUBMITTED; P2: DRAFT; P3: ACCEPTED/CONFIRMED/... (trạng thái orga) | - | không có biên số – chỉ phân hoạch |
| phản hồi before_submission_state_change | P1: không receiver raise SubmissionError | P2: có receiver trả SubmissionError (veto) | không có biên số – chỉ phân hoạch |
| submission._state.adding | P1: True (chưa lưu); P2: False (đã lưu) | - | không có biên số – chỉ phân hoạch |
| tags | P1: rỗng; P2: >=1 tag | - | số tag: 0, 1, nhiều |
| speakers | P1: rỗng; P2: >=1 user | - | số speaker: 0, 1, 2 |
| submission.image | P1: không có; P2: có ảnh | - | không có biên số – chỉ phân hoạch |
| submission.access_code | P1: None; P2: có code (state != DRAFT); P3: có code + DRAFT | - | không có biên số – chỉ phân hoạch |
| invite_addresses | P1: rỗng; P2: >=1 email | - | không có biên số – chỉ phân hoạch |
| send_initial_mails | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| orga | P1: False; P2: True (log orga) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U066-BB-01 | state: P1; adding: P1; tags: P2; speakers: P2; image: P2; access_code: P2; invite_addresses: P2; send_initial_mails: P2; orga: P1 | event có cfp, tag T1,T2; submission mới (chưa lưu) state=submitted, có image; access_code AC maximum_uses=2, redeemed=0; user A | user=U, orga=False, tags=[T1,T2], speakers=[A], invite_addresses=['x@y.org'], send_initial_mails=True | Submission được lưu; KHÔNG gửi before_submission_state_change; gửi submission_state_change(old_state=None); tags={T1,T2}; 1 SpeakerRole cho A; log '.create' person=U, orga=False; process_image('image') được gọi; AC.redeemed=1; tạo invitation cho x@y.org; queue_initial_mails(submission, person=U) được gọi; trả về submission | Đúng như kết quả mong đợi | Pass |
| U066-BB-02 | state: P2; adding: P1; tags: P1; speakers: P1; image: P1; access_code: P3; invite_addresses: P1; send_initial_mails: P1 | submission mới state=draft, không image; access_code AC maximum_uses=1, redeemed=0 | user=U, tags=(), speakers=(), invite_addresses=(), send_initial_mails=False | Lưu submission; KHÔNG gửi submission_state_change; AC.redeemed vẫn 0 (draft không redeem); log .create bị bỏ qua do draft; không có tag, speaker, mail nào | Đúng như kết quả mong đợi | Pass |
| U066-BB-03 | state: P3; veto: P1; adding: P2; access_code: P1; orga: P2 | submission đã save trước với state=accepted; không access_code; receiver before_submission_state_change không lỗi | user=orga, orga=True | Gửi before_submission_state_change(new_state='accepted'); không gọi save() lần nữa; gửi submission_state_change(old_state=None); update_talk_slots tạo slot wip; log '.create' orga=True | Đúng như kết quả mong đợi | Pass |
| U066-BB-04 | state: P1; adding: P1; access_code: P2 (hết lượt) | AC maximum_uses=1, redeemed=1; state=submitted | submission mới (access_code=AC), user=U | Raise SubmissionError('This access code can no longer be used.') (từ redeem_access_code) sau khi submission đã save [NGHI LỖI: submission đã lưu trước khi redeem thất bại nếu không có transaction bao ngoài] | Đúng như kết quả mong đợi | Pass |
| U066-BB-05 | veto: P2 | submission state=accepted; receiver trả SubmissionError('no') | user=orga | Raise SubmissionError('no'); submission KHÔNG được lưu (pk vẫn None) | Đúng như kết quả mong đợi | Pass |
