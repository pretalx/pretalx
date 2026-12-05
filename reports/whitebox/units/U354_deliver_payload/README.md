# U354 · `deliver_payload`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/smtp.py`](../../../../src/pretalx/mail/domain/smtp.py) dòng 202–238 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_mail_domain_smtp_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_smtp_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
202  def deliver_payload(
203      *,
204      event,
205      to,
206      subject,
207      body,
208      html,
209      reply_to=None,
210      cc=None,
211      bcc=None,
212      attachments=None,
213  ):
214      """Synchronously deliver a fully-rendered payload over SMTP.
215  
216      ``to`` may be a string or list. After debug-domain filtering an
217      empty list is a successful no-op. Routes through ``event``'s SMTP
218      backend, or the global one when ``event`` is ``None``.
219  
220      Raises whatever the SMTP backend raises; the caller decides whether
221      to retry or mark a row failed.
222      """
223      to = filter_recipients(to)
224      if not to:
225          return
226      sender, reply_to, backend = resolve_envelope(event, reply_to)
227      email = build_message(
228          to=to,
229          subject=subject,
230          body=body,
231          html=html,
232          reply_to=reply_to,
233          sender=sender,
234          cc=cc,
235          bcc=bcc,
236          attachments=attachments,
237      )
238      backend.send_messages([email])
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L223–224: if not to"}
  B2["L225: return"]
  B3["L226–238: sender, reply_to, backend = r… … backend.send_messages([email])"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L224→L225 (Đúng) | U354-WB-02 |
| 2 | L224→L226 (Sai) | U354-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U354-WB-01 | Kịch bản dựng trong test: builds and sends message | assert sent == [ { "to": ["user@example.org"], "subject": "Hi", "body": "Body", "html": "<p>Body</p>", "reply_to": ["r@x.org"], "sender": "Sender <s@x.org>", "cc": ["cc@x.org"], "bcc": ["bcc@x.org"], "attachments": [], } ] | L224→L226 (Sai) | Pass |
| U354-WB-02 | Kịch bản dựng trong test: noops when filtered empty | assert result is None; assert called == [] | L224→L225 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U354-WB-01: `Unit/whitebox/test_mail_domain_smtp_units.py::test_deliver_payload_builds_and_sends_message`
- U354-WB-02: `Unit/whitebox/test_mail_domain_smtp_units.py::test_deliver_payload_noops_when_filtered_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
