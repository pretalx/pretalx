# U066 · `create_submission`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission.py`](../../../../src/pretalx/submission/domain/submission.py) dòng 36–103 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 20 nút, E = 28 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (= E − N + 2 = 28 − 20 + 2) |
| Nhánh C2 | 18/18 |
| Số test case | 3 |
| File test | [`test_submission_domain_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 36  def create_submission(
 37      *,
 38      submission,
 39      user,
 40      orga=False,
 41      speakers=(),
 42      tags=(),
 43      invite_addresses=(),
 44      send_initial_mails=False,
 45  ):
 46      """Persist a new Submission and apply create-time side effects.
 47  
 48      ``user`` is the creator (for log attribution); ``orga=True`` marks the
 49      creation as an organiser action in the log.
 50      ``invite_addresses`` is routed through ``apply_invite_addresses`` (parked
 51      for drafts, dispatched as invitations otherwise).
 52  
 53      Access-code redemption is skipped for DRAFT proposals (they may be
 54      abandoned, so the code must remain available); ``submit_draft`` consumes
 55      it once the draft becomes real. Likewise the create log is silently
 56      dropped by ``Submission.log_action`` while the state is DRAFT, and
 57      re-fired by ``submit_draft``.
 58  
 59      With ``send_initial_mails=True``, schedules the speaker acknowledgment
 60      (and optional organiser notification).
 61  
 62      Creates with a non-DRAFT, non-SUBMITTED initial state (the orga
 63      creating an already-accepted talk, say) fire ``before_submission_state_change``
 64      first so plugins can veto. Initial DRAFT/SUBMITTED transitions skip the
 65      signal, mirroring ``set_submission_state``.
 66      """
 67      is_speaker_state = submission.state in (
 68          SubmissionStates.SUBMITTED,
 69          SubmissionStates.DRAFT,
 70      )
 71      if not is_speaker_state:
 72          responses = before_submission_state_change.send_robust(
 73              submission.event,
 74              submission=submission,
 75              new_state=submission.state,
 76              user=user,
 77          )
 78          exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
 79          if exceptions:
 80              raise exceptions[0]
 81      if submission._state.adding:
 82          submission.save()
 83      if submission.state != SubmissionStates.DRAFT:
 84          submission_state_change.send_robust(
 85              submission.event, submission=submission, old_state=None, user=user
 86          )
 87      update_talk_slots(submission)
 88      if tags:
 89          submission.tags.set(tags)
 90      # Initial speakers are folded into the ``.create`` log entry below;
 91      # passing no ``log_user`` to ``add_speaker`` skips its own
 92      # ``speakers.add`` log so the audit trail isn't duplicated.
 93      for speaker_user in speakers:
 94          add_speaker(submission, speaker_user.get_speaker(submission.event))
 95      submission.log_action(".create", person=user, orga=orga)
 96      if submission.image:
 97          submission.process_image("image")
 98      if submission.access_code and submission.state != SubmissionStates.DRAFT:
 99          redeem_access_code(submission.access_code)
100      apply_invite_addresses(submission, invite_addresses, sender=user)
101      if send_initial_mails:
102          queue_initial_mails(submission, person=user)
103      return submission
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L67–71: if not is_speaker_state"}
  B2{"L72–79: if exceptions"}
  B3["L80: raise exceptions[0]"]
  B4{"L81: if submission._state.adding"}
  B5["L82: submission.save()"]
  B6{"L83: if submission.state != SubmissionStates.DRAFT"}
  B7["L84: submission_state_change.send_robust("]
  B8{"L87–88: if tags"}
  B9["L89: submission.tags.set(tags)"]
  B10{"L93: for speaker_user in speakers"}
  B11["L94: add_speaker(submission, speaker_user.get_speaker(submission…"]
  B12{"L95–96: if submission.image"}
  B13["L97: submission.process_image(#quot;image#quot;)"]
  B14{"L98: if submission.access_code and submission.state != Submissio…"}
  B15["L99: redeem_access_code(submission.access_code)"]
  B16{"L100–101: if send_initial_mails"}
  B17["L102: queue_initial_mails(submission, person=user)"]
  B18["L103: return submission"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- lặp --> B11
  B10 -- thoát vòng lặp --> B12
  B11 --> B10
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B18
  B18 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L71→L72 (Đúng) | U066-WB-03, U066-WB-01 |
| 2 | L71→L81 (Sai) | U066-WB-02 |
| 3 | L79→L80 (Đúng) | U066-WB-03 |
| 4 | L79→L81 (Sai) | U066-WB-01 |
| 5 | L81→L82 (Đúng) | U066-WB-01 |
| 6 | L81→L83 (Sai) | U066-WB-02 |
| 7 | L83→L84 (Đúng) | U066-WB-01 |
| 8 | L83→L87 (Sai) | U066-WB-02 |
| 9 | L88→L89 (Đúng) | U066-WB-01 |
| 10 | L88→L93 (Sai) | U066-WB-02 |
| 11 | L93→L94 (lặp) | U066-WB-01 |
| 12 | L93→L95 (thoát vòng lặp) | U066-WB-01, U066-WB-02 |
| 13 | L96→L97 (Đúng) | U066-WB-01 |
| 14 | L96→L98 (Sai) | U066-WB-02 |
| 15 | L98→L100 (Sai) | U066-WB-02 |
| 16 | L98→L99 (Đúng) | U066-WB-01 |
| 17 | L101→L102 (Đúng) | U066-WB-01 |
| 18 | L101→L103 (Sai) | U066-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U066-WB-01 | Kịch bản dựng trong test: full side effects | assert result is sub; assert saves == [{}]; assert tags_set == [["t1"]]; … (+6 assert) | L71→L72 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L83→L84 (Đúng); L88→L89 (Đúng); L93→L94 (lặp); L93→L95 (thoát vòng lặp); L96→L97 (Đúng); L98→L99 (Đúng); L101→L102 (Đúng) | Pass |
| U066-WB-02 | Kịch bản dựng trong test: draft minimal path | assert saves == []; assert tags_set == []; assert processed == []; … (+1 assert) | L71→L81 (Sai); L81→L83 (Sai); L83→L87 (Sai); L88→L93 (Sai); L93→L95 (thoát vòng lặp); L96→L98 (Sai); L98→L100 (Sai); L101→L103 (Sai) | Pass |
| U066-WB-03 | Kịch bản dựng trong test: raises on before signal veto | ném SubmissionError | L71→L72 (Đúng); L79→L80 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U066-WB-01: `Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_full_side_effects`
- U066-WB-02: `Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_draft_minimal_path`
- U066-WB-03: `Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_raises_on_before_signal_veto`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
