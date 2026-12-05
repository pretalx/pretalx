# U245 · `task_create_mails_for_template` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/tasks.py` (dòng 148–177)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U245_task_create_mails_for_template.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| template_id | P1: tồn tại | P2: không tồn tại → MailTemplate.DoesNotExist | không có biên số – chỉ phân hoạch |
| recipients | P1: rỗng; P2: list hợp lệ | - | số recipient: 0, 1 |
| skip_queue | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| send_draft | P1: thành công | P2: ném Exception → log, tiếp tục | không có biên số – chỉ phân hoạch |
| **kwargs legacy | P1: không có; P2: có event_id (bị bỏ qua) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U245-BB-01 | template_id: P1; recipients: P1; skip_queue: P1; **kwargs legacy: P2 | template T tồn tại | template_id=T.pk, recipients=[], event_id=5 | Không lỗi; {'count':0,'render_failures':0,'skip_queue':False} | Đúng như kết quả mong đợi | Pass |
| U245-BB-02 | template_id: P1; recipients: P2; skip_queue: P2; send_draft: P1; **kwargs legacy: P1 | speaker S thuộc event của T; mock send_draft | template_id=T.pk, recipients=[{'speaker_id':S.pk}], skip_queue=True | send_draft gọi 1 lần với mail vừa tạo; {'count':1,'render_failures':0,'skip_queue':True} | Đúng như kết quả mong đợi | Pass |
| U245-BB-03 | template_id: P2 | - | template_id=99999, recipients=[] | MailTemplate.DoesNotExist | Đúng như kết quả mong đợi | Pass |
| U245-BB-04 | template_id: P1; recipients: P2; skip_queue: P2; send_draft: P2; **kwargs legacy: P1 | 2 speaker thuộc event; mock send_draft ném RuntimeError | template_id=T.pk, 2 recipient, skip_queue=True | send_draft gọi 2 lần; logger.exception 'Failed to send mail %d' 2 lần; trả count=2 | Đúng như kết quả mong đợi | Pass |
