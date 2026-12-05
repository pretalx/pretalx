# U078 · `resolve_envelope`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/smtp.py`](../../../../src/pretalx/mail/domain/smtp.py) dòng 102–127 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_U078_resolve_envelope.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U078_resolve_envelope.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
102  def resolve_envelope(event, reply_to):
103      """Return ``(sender, reply_to, backend)`` for an outgoing message.
104  
105      ``event`` may be ``None`` for system mails. ``reply_to`` may be a list, a
106      comma-separated string, or falsy; this normalises it to a list and fills in
107      the event default when appropriate.
108      """
109      reply_to = reply_to.split(",") if isinstance(reply_to, str) else (reply_to or [])
110      reply_to = [addr for addr in reply_to if addr]
111  
112      if event is None:
113          return (_format_email(settings.MAIL_FROM, "pretalx"), reply_to, mailers.default)
114  
115      backend = mail_backend_for_event(event)
116      sender = settings.MAIL_FROM
117      if event.mail_settings["smtp_use_custom"]:
118          sender = event.mail_settings["mail_from"] or sender
119  
120      reply_to = reply_to or event.mail_settings["reply_to"]
121      if not reply_to and sender == settings.MAIL_FROM:
122          reply_to = event.email
123      if isinstance(reply_to, str):
124          reply_to = [_format_email(reply_to, str(event.name))]
125  
126      sender = formataddr((str(event.name), parseaddr(sender)[1]))
127      return sender, reply_to, backend
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L109–112: if event is None"}
  B2["L113: return (_format_email(settings.MAIL_FROM, #quot;pretalx#quot;), reply…"]
  B3{"L115–117: if event.mail_settings['smtp_use_custom']"}
  B4["L118: sender = event.mail_settings[#quot;mail_from#quot;] or sender"]
  B5{"L120–121: if not reply_to and sender == settings.MAIL_FROM"}
  B6["L122: reply_to = event.email"]
  B7{"L123: if isinstance(reply_to, str)"}
  B8["L124: reply_to = [_format_email(reply_to, str(event.name))]"]
  B9["L126–127: sender = formataddr((str(even… … return sender, reply_to, back…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L112→L113 (Đúng) | U078-WB-04 |
| 2 | L112→L115 (Sai) | U078-WB-03, U078-WB-02, U078-WB-01 |
| 3 | L117→L118 (Đúng) | U078-WB-03, U078-WB-01 |
| 4 | L117→L120 (Sai) | U078-WB-02 |
| 5 | L121→L122 (Đúng) | U078-WB-02 |
| 6 | L121→L123 (Sai) | U078-WB-03, U078-WB-01 |
| 7 | L123→L124 (Đúng) | U078-WB-02, U078-WB-01 |
| 8 | L123→L126 (Sai) | U078-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U078-WB-01 | Kịch bản dựng trong test: with custom smtp empty mail from and event reply to | assert sender == "PyCon <global@pretalx.org>"; assert reply_to == ["PyCon <team@pycon.org>"] | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| U078-WB-02 | Kịch bản dựng trong test: with event falls back to event email and formats str | assert sender == "PyCon <global@pretalx.org>"; assert reply_to == ["PyCon <orga@pycon.org>"]; assert backend == "default-backend" | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) | Pass |
| U078-WB-03 | Kịch bản dựng trong test: with event custom smtp and reply to list | assert sender == "PyCon <custom@pycon.org>"; assert reply_to == ["r1@pycon.org"]; assert backend == "custom-backend" | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) | Pass |
| U078-WB-04 | Kịch bản dựng trong test: without event | assert sender == "pretalx <noreply@pretalx.org>"; assert reply_to == ["a@x.org", "b@x.org"]; assert backend == "default-backend" | L112→L113 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U078-WB-01: `Unit/bo_test_c2/test_U078_resolve_envelope.py::test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to`
- U078-WB-02: `Unit/bo_test_c2/test_U078_resolve_envelope.py::test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str`
- U078-WB-03: `Unit/bo_test_c2/test_U078_resolve_envelope.py::test_resolve_envelope_with_event_custom_smtp_and_reply_to_list`
- U078-WB-04: `Unit/bo_test_c2/test_U078_resolve_envelope.py::test_resolve_envelope_without_event`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
