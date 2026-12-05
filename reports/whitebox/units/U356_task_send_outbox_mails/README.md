# U356 · `task_send_outbox_mails`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/tasks.py`](../../../../src/pretalx/mail/tasks.py) dòng 181–199 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (đồ thị có P = 2 thành phần rời: E − N + 2P = 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U356_task_send_outbox_mails.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U356_task_send_outbox_mails.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
180  @app.task(bind=True, name="pretalx.mail.send_outbox_mails")
181  def task_send_outbox_mails(self, *, event_id, mail_pks, requestor_id=None):
182      """Send a batch of queued mails from the outbox."""
183      from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
184      from pretalx.mail.domain.queue import send_outbox_mails  # noqa: PLC0415 -- leaf
185      from pretalx.person.models import User  # noqa: PLC0415 -- leaf
186  
187      with scopes_disabled():
188          event = Event.objects.get(pk=event_id)
189          requestor = (
190              User.objects.filter(pk=requestor_id).first() if requestor_id else None
191          )
192  
193      with scope(event=event):
194          return send_outbox_mails(
195              event=event,
196              mail_pks=mail_pks,
197              requestor=requestor,
198              progress=partial(progress_callback, self),
199          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L183: from pretalx.event.models import Event # noqa: PLC0415 -- l…"]
  B2["L187–194: with scopes_disabled(): … return send_outbox_mails("]
  EXIT(["Kết thúc"])
  START --> B1
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `requestor_id` (L190) | biểu thức ba ngôi | Đúng: U356-WB-01 | Sai: U356-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U356-WB-01 | requestor_id=99 | assert result == {"sent": 2}; assert calls[0]["event"] is event; assert calls[0]["mail_pks"] == [1, 2]; … (+1 assert) | requestor_id = Đúng | Pass |
| U356-WB-02 | requestor_id=None | assert result == {"sent": 2}; assert calls[0]["event"] is event; assert calls[0]["mail_pks"] == [1, 2]; … (+1 assert) | requestor_id = Sai | Pass |

Test tương ứng (pytest node id):

- U356-WB-01: `Unit/bo_test_c2/test_U356_task_send_outbox_mails.py::test_task_send_outbox_mails_resolves_optional_requestor[99]`
- U356-WB-02: `Unit/bo_test_c2/test_U356_task_send_outbox_mails.py::test_task_send_outbox_mails_resolves_optional_requestor[None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
