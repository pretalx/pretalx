# U096 · `send_draft`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/send.py`](../../../../src/pretalx/mail/domain/send.py) dòng 53–108 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 5 |
| File test | [`test_mail_domain_send_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_send_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 53  def send_draft(mail, *, requestor=None, orga: bool = True) -> None:
 54      """Hand a saved DRAFT :class:`QueuedMail` to the worker for delivery.
 55  
 56      Requires ``mail.pk``; for unsaved mails see :func:`send_transient`.
 57      """
 58      if mail._state.adding:
 59          raise RuntimeError("send_draft requires a persisted mail")
 60  
 61      if mail.state in (QueuedMailStates.SENT, QueuedMailStates.SENDING):
 62          raise ValidationError(
 63              _("This email has been sent already. It cannot be sent again.")
 64          )
 65  
 66      event = mail.event
 67  
 68      with transaction.atomic():
 69          if event:
 70              queuedmail_pre_send.send_robust(sender=event, mail=mail)
 71  
 72          if mail.sent is not None or mail.state in (
 73              QueuedMailStates.SENT,
 74              QueuedMailStates.SENDING,
 75          ):
 76              # A pre_send signal handler does the sending; nothing left to do.
 77              if mail.sent and mail.state != QueuedMailStates.SENT:
 78                  mail.state = QueuedMailStates.SENT
 79                  mail.save(update_fields=["state", "sent"])
 80              return
 81  
 82          mail.state = QueuedMailStates.SENDING
 83          mail.error_data = None
 84          mail.error_timestamp = None
 85          mail.save(update_fields=["state", "error_data", "error_timestamp"])
 86  
 87      # Dispatch outside the atomic block so the worker observes the
 88      # SENDING row instead of racing the commit. Do not move this back
 89      # inside the transaction.
 90      try:
 91          task_send_draft.apply_async(args=[mail.pk], ignore_result=True)
 92      except (OSError, OperationalError) as exc:
 93          mail.mark_failed(exc)
 94          return
 95  
 96      mail.log_action(
 97          "pretalx.mail.sent",
 98          person=requestor,
 99          orga=orga,
100          data={
101              "to_speakers": [
102                  (speaker.pk, speaker.effective_email)
103                  for speaker in mail.to_speakers.select_related("user")
104              ]
105          },
106      )
107      if event:
108          queuedmail_post_send.send_robust(sender=event, mail=mail)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L58: if mail._state.adding"}
  B2["L59: raise RuntimeError(#quot;send_draft requires a persisted mail#quot;)"]
  B3{"L61: if mail.state in (QueuedMailStates.SENT, QueuedMailStates.S…"}
  B4["L62: raise ValidationError("]
  B5{"L66–69: if event"}
  B6["L70: queuedmail_pre_send.send_robust(sender=event, mail=mail)"]
  B7{"L72: if mail.sent is not None or mail.state in (QueuedMailStates…"}
  B8{"L77: if mail.sent and mail.state != QueuedMailStates.SENT"}
  B9["L78–79: mail.state = QueuedMailStates… … mail.save(update_fields=[#quo…"]
  B10["L80: return"]
  B11{"L82–107: if event"}
  B12["L92–94: except (OSError, OperationalE… … return"]
  B13["L108: queuedmail_post_send.send_robust(sender=event, mail=mail)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> EXIT
  B11 -- Đúng --> B13
  B11 -- Sai --> EXIT
  B12 --> EXIT
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L58→L59 (Đúng) | U096-WB-04 |
| 2 | L58→L61 (Sai) | U096-WB-01, U096-WB-05, U096-WB-03, U096-WB-02 |
| 3 | L61→L62 (Đúng) | U096-WB-03 |
| 4 | L61→L66 (Sai) | U096-WB-01, U096-WB-05, U096-WB-02 |
| 5 | L69→L70 (Đúng) | U096-WB-01, U096-WB-05, U096-WB-02 |
| 6 | L69→L72 (Sai) | U096-WB-01 |
| 7 | L72→L77 (Đúng) | U096-WB-05, U096-WB-02 |
| 8 | L72→L82 (Sai) | U096-WB-01 |
| 9 | L77→L78 (Đúng) | U096-WB-05 |
| 10 | L77→L80 (Sai) | U096-WB-02 |
| 11 | L107→L108 (Đúng) | U096-WB-01 |
| 12 | L107→thoát hàm (Sai) | U096-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U096-WB-01 | Kịch bản dựng trong test: dispatches logs and fires post send with and without event | assert apply_calls == [{"args": [42], "ignore_result": True}]; assert mail_with_event.logged == [ ( "pretalx.mail.sent", { "person": requestor, "orga": False, "data": {"to_speakers": [(9, "ada@example.com")]}, }, ) ]; assert len(pre_calls) == 1; … (+1 assert) | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L69→L72 (Sai); L72→L82 (Sai); L107→L108 (Đúng); L107→thoát hàm (Sai) | Pass |
| U096-WB-02 | sent_value='2025-01-01T00:00:00Z'; new_state=QueuedMailStates.SENT | assert mail.saved_updates == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L80 (Sai) | Pass |
| U096-WB-03 | state=QueuedMailStates.SENDING | ném ValidationError | L58→L61 (Sai); L61→L62 (Đúng) | Pass |
| U096-WB-04 | Kịch bản dựng trong test: requires persisted mail | ném RuntimeError | L58→L59 (Đúng) | Pass |
| U096-WB-05 | Kịch bản dựng trong test: returns early when pre send marks sent without updating state | assert mail.state == QueuedMailStates.SENT; assert mail.saved_updates == [["state", "sent"]]; assert apply_calls == [] | L58→L61 (Sai); L61→L66 (Sai); L69→L70 (Đúng); L72→L77 (Đúng); L77→L78 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U096-WB-01: `Unit/whitebox/test_mail_domain_send_units.py::test_send_draft_dispatches_logs_and_fires_post_send_with_and_without_event`
- U096-WB-02: `Unit/whitebox/test_mail_domain_send_units.py::test_send_draft_returns_early_when_pre_send_already_set_sent_or_sending[2025-01-01T00:00:00Z-sent]`
- U096-WB-03: `Unit/whitebox/test_mail_domain_send_units.py::test_send_draft_rejects_already_sent_or_sending[sending]`
- U096-WB-04: `Unit/whitebox/test_mail_domain_send_units.py::test_send_draft_requires_persisted_mail`
- U096-WB-05: `Unit/whitebox/test_mail_domain_send_units.py::test_send_draft_returns_early_when_pre_send_marks_sent_without_updating_state`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
