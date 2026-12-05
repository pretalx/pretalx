# U077 · `save_draft` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 25–59)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U077_save_draft.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| to_speakers | P1: None; P2: list speaker đều có effective_email; P3: list có speaker không email (bị loại + log) | - | số speaker hợp lệ sau lọc: 0, 1, 2 |
| to | P1: None (giữ mail.to); P2: chuỗi địa chỉ | - | không có biên số – chỉ phân hoạch |
| mail.to (sau gán) | P1: rỗng; P2: có địa chỉ | - | không có biên số – chỉ phân hoạch |
| attachments | P1: None; P2: list | - | không có biên số – chỉ phân hoạch |
| submissions | P1: None/[]; P2: list submission | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U077-BB-01 | to_speakers: P1; to: P1; mail.to (sau gán): P1; attachments: P1; submissions: P1 | mail chưa lưu, mail.to='' | save_draft(mail) | None; mail không được lưu | Đúng như kết quả mong đợi | Pass |
| U077-BB-02 | to_speakers: P2; to: P2; mail.to (sau gán): P2; attachments: P2; submissions: P2 | mail chưa lưu, mail.to=''; s1.effective_email='s1@x.org' | save_draft(mail, to='a@x.org', to_speakers=[s1], submissions=[sub], attachments=[{'name':'a.txt','content':'x','content_type':'text/plain'}]) | Trả mail; mail.pk khác None (insert); mail.to=='a@x.org'; mail.to_speakers=={s1}; mail.submissions=={sub}; mail.attachments bằng list truyền vào | Đúng như kết quả mong đợi | Pass |
| U077-BB-03 | to_speakers: P3; to: P1; mail.to (sau gán): P2; attachments: P1; submissions: P1 | mail chưa lưu, mail.to='a@x.org', mail.attachments=[A]; s2.effective_email='' | save_draft(mail, to_speakers=[s2]) | Trả mail đã lưu, mail.to=='a@x.org', to_speakers rỗng; mail.attachments vẫn [A]; s2.log_action('pretalx.mail.skipped', orga=True, data={'subject': ...}) được gọi; logger.warning 'Dropping mail recipient ...' | Đúng như kết quả mong đợi | Pass |
