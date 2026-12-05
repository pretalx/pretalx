# U353 · `render_template_to_mail` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 119–148)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U353_render_template_to_mail.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| template._state.adding | P1: False (đã lưu) | P2: True (chưa lưu) → ValueError | không có biên số – chỉ phân hoạch |
| template.reply_to/bcc | P1: rỗng; P2: có giá trị | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U353-BB-01 | template._state.adding: P1; template.reply_to/bcc: P2 | template đã lưu, subject='S', text='T', reply_to='r@x.org', bcc='b@x.org' | render_template_to_mail(t, locale='en') | mail.template==t; mail.reply_to=='r@x.org'; mail.bcc=='b@x.org'; mail.subject=='S'; mail.event==t.event; mail chưa lưu | Đúng như kết quả mong đợi | Pass |
| U353-BB-02 | template._state.adding: P1; template.reply_to/bcc: P1 | template đã lưu, reply_to='', bcc='' | render_template_to_mail(t) | mail.reply_to=='' ; mail.bcc=='' | Đúng như kết quả mong đợi | Pass |
| U353-BB-03 | template._state.adding: P2 | MailTemplate(event=E, subject='S', text='T') chưa save | render_template_to_mail(t) | ValueError 'render_template_to_mail requires a saved MailTemplate; use render_to_mail for ad-hoc subject/text strings.' | Đúng như kết quả mong đợi | Pass |
