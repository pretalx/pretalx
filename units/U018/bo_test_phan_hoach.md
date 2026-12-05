# U018 · `get_mail_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 85–121)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U018_get_mail_context.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| safe_extra_context | P1: None/{}; P2: dict giá trị SafeString/số; P3: có UrlString (được chuyển thành mark_safe(value.full())) | P4: giá trị str thường → TypeError (qua _validate_safe_extra_context) | không có biên số – chỉ phân hoạch |
| kwargs | P1: giá trị None bị loại; P2: giá trị khác None | - | không có biên số – chỉ phân hoạch |
| submission/slot | P1: có submission, không slot, submission.slot có start và room → thêm slot; P2: slot thiếu start hoặc room → không thêm; P3: đã có slot trong kwargs | - | không có biên số – chỉ phân hoạch |
| user / recipient_account | P1: không có user; P2: user có account; P3: user không có account (degrade) | - | không có biên số – chỉ phân hoạch |
| placeholder.required_context | P1: đủ trong kwargs → đăng ký; P2: thiếu → bỏ | - | không có biên số – chỉ phân hoạch |
| placeholder.account_required | P1: False; P2: True + degrade → values='' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U018-BB-01 | safe_extra_context: P1; kwargs: P2; submission/slot: P1; user / recipient_account: P1; placeholder.required_context: P1; placeholder.account_required: P1 | placeholder 'event_name' required_context=['event'], account_required=False; sub.slot có start=2026-06-10 10:00, room=R | get_mail_context(event=E, submission=sub) | context_args=={'event':E,'submission':sub,'slot':sub.slot}; 'event_name' có trong placeholders; values=={} | Đúng như kết quả mong đợi | Pass |
| U018-BB-02 | safe_extra_context: P2; kwargs: P1; submission/slot: P2; user / recipient_account: P3; placeholder.required_context: P1; placeholder.account_required: P2 | placeholder 'login_link' required_context=['user'], account_required=True; recipient_account(u) trả None; sub.slot có start=None | get_mail_context(event=E, submission=sub, user=u, slot=None, safe_extra_context={'count':3,'msg':mark_safe('<b>x</b>')}) | context_args=={'event':E,'submission':sub,'user':u} (slot=None bị loại, không tự thêm slot); values=={'login_link':'','count':3,'msg':'<b>x</b>'}; 'login_link' không có trong placeholders | Đúng như kết quả mong đợi | Pass |
| U018-BB-03 | safe_extra_context: P3; kwargs: P2; submission/slot: P3; user / recipient_account: P2; placeholder.required_context: P2 | UrlString url với url.full()='https://x/y'; placeholder giả 'room_x' required_context=['room']; placeholder 'login_link' required_context=['user'], account_required=True; recipient_account(u) trả account; slot S2 khác sub.slot | get_mail_context(event=E, submission=sub, slot=S2, user=u, safe_extra_context={'link':url}) | values['link'] là SafeString 'https://x/y'; context_args['slot'] is S2; 'room_x' không có trong placeholders; 'login_link' có trong placeholders, không có trong values | Đúng như kết quả mong đợi | Pass |
| U018-BB-04 | safe_extra_context: P4; kwargs: P2 | - | get_mail_context(event=E, safe_extra_context={'name':'plain'}) | TypeError "safe_extra_context['name'] must be a SafeString ... got 'str'..." | Đúng như kết quả mong đợi | Pass |
