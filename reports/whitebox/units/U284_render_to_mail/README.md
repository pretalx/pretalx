# U284 · `render_to_mail`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 3/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/render.py`](../../../../src/pretalx/mail/domain/render.py) dòng 61–102 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_mail_domain_render_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_render_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 61  def render_to_mail(
 62      *,
 63      subject_template,
 64      text_template,
 65      event=None,
 66      locale=None,
 67      safe_extra_context=None,
 68      context_kwargs=None,
 69  ):
 70      """Render raw subject/text strings against the placeholder context
 71      and return an unsaved :class:`QueuedMail`. Use this for ad-hoc
 72      content (system mails, on-the-fly invitations); for organiser-managed
 73      :class:`MailTemplate`s, prefer :func:`render_template_to_mail`.
 74  
 75      ``event`` may be ``None`` for global system mails (password resets,
 76      organiser team invites). If set, it is injected into the context.
 77  
 78      Recipient and envelope fields (``to``, ``reply_to``, ``bcc``,
 79      ``template``) are not rendering inputs and are left for the caller
 80      to set on the returned mail before persisting or dispatching.
 81      """
 82      context_kwargs = {**(context_kwargs or {}), "event": event}
 83      with override(locale):
 84          context = get_mail_context(
 85              safe_extra_context=safe_extra_context, **context_kwargs
 86          )
 87          try:
 88              subject = format_map(subject_template, context, mode=MODE_PLAIN)
 89              text = format_map(text_template, context, mode=MODE_PLAIN)
 90              text_html = render_mail_body(
 91                  format_map(text_template, context, mode=MODE_HTML)
 92              )
 93          except KeyError as e:
 94              raise SendMailException(
 95                  f"Experienced KeyError when rendering email text: {e!s}"
 96              ) from e
 97  
 98          subject = FormattedString(truncate_subject(subject))
 99  
100          return QueuedMail(
101              event=event, subject=subject, text=text, text_html=text_html, locale=locale
102          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L82–100: context_kwargs = {**(context_… … return QueuedMail("]
  B2["L93–94: except KeyError as e: … raise SendMailException("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `context_kwargs` (L82) | toán hạng or | Đúng: U284-WB-02 | Sai: U284-WB-01 |
| 2 | `except KeyError` (L93) | except | khớp: U284-WB-01 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U284-WB-01 | Kịch bản dựng trong test: wraps key error as send mail exception | ném SendMailException | context_kwargs = Sai; except KeyError = khớp | Pass |
| U284-WB-02 | Kịch bản dựng trong test: renders and truncates subject | assert captured["safe_extra_context"] == {"k": 1}; assert captured["kwargs"] == {"user": "u", "event": None}; assert len(mail.subject) == 199; … (+5 assert) | context_kwargs = Đúng | Pass |

Test tương ứng (pytest node id):

- U284-WB-01: `Unit/whitebox/test_mail_domain_render_units.py::test_render_to_mail_wraps_key_error_as_send_mail_exception`
- U284-WB-02: `Unit/whitebox/test_mail_domain_render_units.py::test_render_to_mail_renders_and_truncates_subject`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
