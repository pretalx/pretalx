# U356 · `task_send_outbox_mails` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/tasks.py` (dòng 181–199)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U356_task_send_outbox_mails.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event_id | P1: tồn tại | P2: không tồn tại → Event.DoesNotExist | không có biên số – chỉ phân hoạch |
| requestor_id | P1: None/0 → requestor=None; P2: id user tồn tại; P3: id không tồn tại → None | - | không có biên số – chỉ phân hoạch |
| mail_pks | P1: rỗng; P2: list pk | - | số pk: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U356-BB-01 | event_id: P1; requestor_id: P1; mail_pks: P2 | event E; mock send_outbox_mails trả 3 | event_id=E.pk, mail_pks=[1,2,3], requestor_id=None | send_outbox_mails gọi với event=E, mail_pks=[1,2,3], requestor=None, progress=partial; trả 3 | Đúng như kết quả mong đợi | Pass |
| U356-BB-02 | event_id: P1; requestor_id: P2; mail_pks: P1 | event E; user U; mock send_outbox_mails trả 0 | event_id=E.pk, mail_pks=[], requestor_id=U.pk | send_outbox_mails nhận event=E, mail_pks=[], requestor=U; trả 0 | Đúng như kết quả mong đợi | Pass |
| U356-BB-03 | event_id: P1; requestor_id: P3; mail_pks: P2 | event E; mock send_outbox_mails | event_id=E.pk, mail_pks=[1], requestor_id=99999 | send_outbox_mails nhận requestor=None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| U356-BB-04 | event_id: P2 | - | event_id=99999, mail_pks=[] | Event.DoesNotExist | Đúng như kết quả mong đợi | Pass |
