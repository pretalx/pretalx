# U245 · `task_create_mails_for_template`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/tasks.py`](../../../../src/pretalx/mail/tasks.py) dòng 148–177 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 8 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (đồ thị có P = 2 thành phần rời: E − N + 2P = 4) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U245_task_create_mails_for_template.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U245_task_create_mails_for_template.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
147  @app.task(bind=True, name="pretalx.mail.generate_mails")
148  def task_create_mails_for_template(
149      self, *, template_id, recipients, skip_queue=False, **kwargs
150  ):
151      """Generate (and optionally send) emails from a template for a list of recipients.
152  
153      ``**kwargs`` swallows legacy parameters from in-flight tasks queued by
154      older deploys (notably ``event_id``); drop in 2027.
155      """
156      from pretalx.mail.domain.queue import bulk_create_drafts  # noqa: PLC0415 -- leaf
157      from pretalx.mail.domain.send import send_draft  # noqa: PLC0415 -- leaf
158      from pretalx.mail.models import MailTemplate  # noqa: PLC0415 -- leaf
159  
160      template = MailTemplate.objects.with_scopes_disabled().get(pk=template_id)
161  
162      with scope(event=template.event):
163          saved_mails, render_failures = bulk_create_drafts(
164              template, recipients, progress=partial(progress_callback, self)
165          )
166          if skip_queue:
167              for mail in saved_mails:
168                  try:
169                      send_draft(mail)
170                  except Exception:
171                      logger.exception("Failed to send mail %d", mail.pk)
172  
173      return {
174          "count": len(saved_mails),
175          "render_failures": render_failures,
176          "skip_queue": skip_queue,
177      }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L156: from pretalx.mail.domain.queue import bulk_create_drafts # …"]
  B2{"L160–166: if skip_queue"}
  B3{"L167: for mail in saved_mails"}
  B4["L168–169: try: … send_draft(mail)"]
  B5["L170–171: except Exception: … logger.exception(#quot;Failed…"]
  B6["L173: return {"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B6
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B6
  B4 --> B3
  B5 --> B3
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L166→L167 (Đúng) | U245-WB-01 |
| 2 | L166→L173 (Sai) | U245-WB-02 |
| 3 | L167→L168 (lặp) | U245-WB-01 |
| 4 | L167→L173 (thoát vòng lặp) | U245-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U245-WB-01 | Kịch bản dựng trong test: sends and logs failures | assert result == {"count": 2, "render_failures": 0, "skip_queue": True}; assert sent == [mail_ok]; assert logged == [("Failed to send mail %d", 12)] | L166→L167 (Đúng); L167→L168 (lặp); L167→L173 (thoát vòng lặp) | Pass |
| U245-WB-02 | Kịch bản dựng trong test: queues without sending | assert result == {"count": 1, "render_failures": 2, "skip_queue": False}; assert sent == [] | L166→L173 (Sai) | Pass |

Test tương ứng (pytest node id):

- U245-WB-01: `Unit/bo_test_c2/test_U245_task_create_mails_for_template.py::test_task_create_mails_for_template_sends_and_logs_failures`
- U245-WB-02: `Unit/bo_test_c2/test_U245_task_create_mails_for_template.py::test_task_create_mails_for_template_queues_without_sending`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
