# U284 · `render_to_mail` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 61–102)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U284_render_to_mail.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event | P1: None (mail hệ thống); P2: Event | - | không có biên số – chỉ phân hoạch |
| subject_template/text_template | P1: chỉ dùng placeholder có trong context | P2: dùng placeholder không có → KeyError → SendMailException | không có biên số – chỉ phân hoạch |
| độ dài subject sau render | P1: ≤200 giữ nguyên; P2: >200 cắt còn 198 ký tự + '…' | - | 199, 200, 201 |
| context_kwargs | P1: None; P2: dict | - | không có biên số – chỉ phân hoạch |
| locale | P1: None; P2: mã ngôn ngữ | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U284-BB-01 | event: P1; subject_template/text_template: P1; độ dài subject sau render: P1; context_kwargs: P1; locale: P1 | - | subject_template='Reset', text_template='Click', event=None | QueuedMail chưa lưu: event=None, subject=='Reset' (FormattedString), text=='Click', text_html là HTML render từ 'Click', locale=None | Đúng như kết quả mong đợi | Pass |
| U284-BB-02 | event: P2; subject_template/text_template: P1; độ dài subject sau render: P2; context_kwargs: P2; locale: P2 | E.name='Conf'; S là speaker | subject_template='{event_name}'+'a'*200, text_template='Hi {name}', event=E, locale='de', context_kwargs={'user':Recipient(S)} | mail.subject=='Conf'+'a'*194+'…' (len 199); mail.text chứa tên S; mail.event==E; mail.locale=='de' | Đúng như kết quả mong đợi | Pass |
| U284-BB-03 | event: P2; subject_template/text_template: P2; context_kwargs: P1; locale: P1 | - | subject_template='{khong_co}', text_template='x', event=E | SendMailException 'Experienced KeyError when rendering email text: ...' | Đúng như kết quả mong đợi | Pass |
