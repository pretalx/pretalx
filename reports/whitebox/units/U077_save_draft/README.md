# U077 · `save_draft`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/queue.py`](../../../../src/pretalx/mail/domain/queue.py) dòng 25–59 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 19 nút, E = 26 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 26 − 19 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 3 |
| File test | [`test_mail_domain_queue_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_queue_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
25  def save_draft(mail, *, to=None, to_speakers=None, submissions=None, attachments=None):
26      """Persist a rendered QueuedMail as a DRAFT row in the outbox.
27  
28      Speakers without an effective email are excluded here. If the email
29      is meant to be sent immediately, use pretalx.mail.domain.send.send_draft.
30      """
31      if to_speakers is not None:
32          to_speakers = list(to_speakers)
33          for speaker in to_speakers:
34              if not speaker.effective_email:
35                  speaker.log_action(
36                      "pretalx.mail.skipped",
37                      orga=True,
38                      data={"subject": str(mail.subject)},
39                  )
40                  logger.warning(
41                      "Dropping mail recipient %s: no effective email", speaker.code
42                  )
43          to_speakers = [s for s in to_speakers if s.effective_email]
44      if to is not None:
45          mail.to = to
46      if not mail.to and not to_speakers:
47          return None
48      if attachments is not None:
49          mail.attachments = attachments
50  
51      #  We use .add for related keys here. Safe because the mail is always
52      #  created here (guaranteed by the force_insert). Using .set runs a +1
53      #  membership query, which hurts badly in bulk mail sending.
54      mail.save(force_insert=True)
55      if to_speakers:
56          mail.to_speakers.add(*to_speakers)
57      if submissions:
58          mail.submissions.add(*submissions)
59      return mail
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L31: if to_speakers is not None"}
  B2["L32: to_speakers = list(to_speakers)"]
  B3{"L33: for speaker in to_speakers"}
  B4{"L34: if not speaker.effective_email"}
  B5["L35–40: speaker.log_action( … logger.warning("]
  B6["L43: to_speakers = [s for s in to_speakers if s.effective_email]"]
  B7{"L44: if to is not None"}
  B8["L45: mail.to = to"]
  B9{"L46: if not mail.to and (not to_speakers)"}
  B10["L47: return None"]
  B11{"L48: if attachments is not None"}
  B12["L49: mail.attachments = attachments"]
  B13{"L54–55: if to_speakers"}
  B14["L56: mail.to_speakers.add(*to_speakers)"]
  B15{"L57: if submissions"}
  B16["L58: mail.submissions.add(*submissions)"]
  B17["L59: return mail"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B6
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> B3
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L31→L32 (Đúng) | U077-WB-03, U077-WB-01 |
| 2 | L31→L44 (Sai) | U077-WB-02 |
| 3 | L33→L34 (lặp) | U077-WB-03, U077-WB-01 |
| 4 | L33→L43 (thoát vòng lặp) | U077-WB-03, U077-WB-01 |
| 5 | L34→L33 (Sai) | U077-WB-01 |
| 6 | L34→L35 (Đúng) | U077-WB-03, U077-WB-01 |
| 7 | L44→L45 (Đúng) | U077-WB-01 |
| 8 | L44→L46 (Sai) | U077-WB-03, U077-WB-02 |
| 9 | L46→L47 (Đúng) | U077-WB-03 |
| 10 | L46→L48 (Sai) | U077-WB-02, U077-WB-01 |
| 11 | L48→L49 (Đúng) | U077-WB-01 |
| 12 | L48→L54 (Sai) | U077-WB-02 |
| 13 | L55→L56 (Đúng) | U077-WB-01 |
| 14 | L55→L57 (Sai) | U077-WB-02 |
| 15 | L57→L58 (Đúng) | U077-WB-01 |
| 16 | L57→L59 (Sai) | U077-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U077-WB-01 | Kịch bản dựng trong test: persists with to attachments speakers and submissions | assert result is mail; assert mail.to == "extra@example.com"; assert mail.attachments == [{"name": "a.txt"}]; … (+3 assert) | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L33 (Sai); L34→L35 (Đúng); L44→L45 (Đúng); L46→L48 (Sai); L48→L49 (Đúng); L55→L56 (Đúng); L57→L58 (Đúng) | Pass |
| U077-WB-02 | Kịch bản dựng trong test: persists with only to and no m2m | assert result is mail; assert mail.saved_force_insert is True; assert mail.to_speakers.added == []; … (+1 assert) | L31→L44 (Sai); L44→L46 (Sai); L46→L48 (Sai); L48→L54 (Sai); L55→L57 (Sai); L57→L59 (Sai) | Pass |
| U077-WB-03 | Kịch bản dựng trong test: returns none when no recipients remain | assert result is None; assert mail.saved_force_insert is None; assert logged == [ ("pretalx.mail.skipped", {"orga": True, "data": {"subject": "Hello"}}) ] | L31→L32 (Đúng); L33→L34 (lặp); L33→L43 (thoát vòng lặp); L34→L35 (Đúng); L44→L46 (Sai); L46→L47 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U077-WB-01: `Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_persists_with_to_attachments_speakers_and_submissions`
- U077-WB-02: `Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_persists_with_only_to_and_no_m2m`
- U077-WB-03: `Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_returns_none_when_no_recipients_remain`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
