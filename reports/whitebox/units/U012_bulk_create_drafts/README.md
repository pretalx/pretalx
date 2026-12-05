# U012 · `bulk_create_drafts`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/queue.py`](../../../../src/pretalx/mail/domain/queue.py) dòng 62–151 |
| Độ phức tạp Radon (CC) | 24 |
| CFG | N = 25 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 34 − 25 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 2 |
| File test | [`test_U012_bulk_create_drafts.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U012_bulk_create_drafts.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 62  def bulk_create_drafts(template, recipients, *, progress=None):
 63      """Bulk-render the template over recipient data, collapsing
 64      identical (speaker, subject, text) tuples and saving unique
 65      emails as draft.
 66  
 67      Returns (saved_mails, render_failures).
 68      """
 69      event = template.event
 70  
 71      speaker_ids = {r["speaker_id"] for r in recipients if "speaker_id" in r}
 72      speakers_by_id = {
 73          s.pk: s
 74          for s in SpeakerProfile.objects.filter(
 75              pk__in=speaker_ids, event=event
 76          ).select_related("user", "event")
 77      }
 78      user_ids = {r["user_id"] for r in recipients if "speaker_id" not in r}
 79      speakers_by_user_id = {
 80          s.user_id: s
 81          for s in SpeakerProfile.objects.filter(
 82              user_id__in=user_ids, event=event
 83          ).select_related("user", "event")
 84      }
 85  
 86      sub_ids = {r["submission_id"] for r in recipients if "submission_id" in r}
 87      subs_by_id = {
 88          s.pk: s
 89          for s in Submission.objects.filter(pk__in=sub_ids, event=event).select_related(
 90              "track", "submission_type", "event"
 91          )
 92      }
 93  
 94      slot_ids = {r["slot_id"] for r in recipients if "slot_id" in r}
 95      slots_by_id = {
 96          s.pk: s
 97          for s in TalkSlot.objects.filter(
 98              pk__in=slot_ids, schedule__event=event
 99          ).select_related(
100              "submission",
101              "submission__event",
102              "submission__track",
103              "submission__submission_type",
104              "schedule",
105              "room",
106          )
107      }
108  
109      total = len(recipients)
110      render_failures = 0
111      dedup_groups = {}
112  
113      for i, entry in enumerate(recipients):
114          if progress:
115              progress(i + 1, total)
116          if speaker_id := entry.get("speaker_id"):
117              speaker = speakers_by_id.get(speaker_id)
118          else:
119              speaker = speakers_by_user_id.get(entry["user_id"])
120          if speaker is None:
121              continue
122  
123          context = {"user": Recipient(speaker)}
124          if submission_id := entry.get("submission_id"):
125              context["submission"] = subs_by_id.get(submission_id)
126          if slot_id := entry.get("slot_id"):
127              context["slot"] = slots_by_id.get(slot_id)
128  
129          locale = speaker.effective_locale
130          if submission := context.get("submission"):
131              locale = submission.get_email_locale(locale)
132  
133          try:
134              mail = render_template_to_mail(
135                  template, locale=locale, context_kwargs=context
136              )
137          except SendMailException:
138              render_failures += 1
139              continue
140  
141          key = (speaker, mail.subject, mail.text)
142          _, submissions = dedup_groups.setdefault(key, (mail, []))
143          if submission := context.get("submission"):
144              submissions.append(submission)
145  
146      saved_mails = []
147      with transaction.atomic():
148          for (speaker, _, _), (mail, submissions) in dedup_groups.items():
149              if save_draft(mail, to_speakers=[speaker], submissions=submissions):
150                  saved_mails.append(mail)
151      return saved_mails, render_failures
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L69–111: event = template.event … dedup_groups = {}"]
  B2{"L113: for (i, entry) in enumerate(recipients)"}
  B3{"L114: if progress"}
  B4["L115: progress(i + 1, total)"]
  B5{"L116: if (speaker_id := entry.get('speaker_id'))"}
  B6["L117: speaker = speakers_by_id.get(speaker_id)"]
  B7["L119: speaker = speakers_by_user_id.get(entry[#quot;user_id#quot;])"]
  B8{"L120: if speaker is None"}
  B9["L121: continue"]
  B10{"L123–124: if (submission_id := entry.get('submission_id'))"}
  B11["L125: context[#quot;submission#quot;] = subs_by_id.get(submission_id)"]
  B12{"L126: if (slot_id := entry.get('slot_id'))"}
  B13["L127: context[#quot;slot#quot;] = slots_by_id.get(slot_id)"]
  B14{"L129–130: if (submission := context.get('submission'))"}
  B15["L131: locale = submission.get_email_locale(locale)"]
  B16{"L133–143: if (submission := context.get('submission'))"}
  B17["L137–139: except SendMailException: … continue"]
  B18["L144: submissions.append(submission)"]
  B19["L146–147: saved_mails = [] … with transaction.atomic():"]
  B20{"L148: for ((speaker, _, _), (mail, submissions)) in dedup_groups.…"}
  B21{"L149: if save_draft(mail, to_speakers=[speaker], submissions=subm…"}
  B22["L150: saved_mails.append(mail)"]
  B23["L151: return saved_mails, render_failures"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B19
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B2
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 -- Sai --> B2
  B16 -- Đúng --> B18
  B17 --> B2
  B18 --> B2
  B19 --> B20
  B20 -- lặp --> B21
  B20 -- thoát vòng lặp --> B23
  B21 -- Sai --> B20
  B21 -- Đúng --> B22
  B22 --> B20
  B23 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L113→L114 (lặp) | U012-WB-02, U012-WB-01 |
| 2 | L113→L146 (thoát vòng lặp) | U012-WB-02, U012-WB-01 |
| 3 | L114→L115 (Đúng) | U012-WB-01 |
| 4 | L114→L116 (Sai) | U012-WB-02 |
| 5 | L116→L117 (Đúng) | U012-WB-02, U012-WB-01 |
| 6 | L116→L119 (Sai) | U012-WB-01 |
| 7 | L120→L121 (Đúng) | U012-WB-01 |
| 8 | L120→L123 (Sai) | U012-WB-02, U012-WB-01 |
| 9 | L124→L125 (Đúng) | U012-WB-01 |
| 10 | L124→L126 (Sai) | U012-WB-02, U012-WB-01 |
| 11 | L126→L127 (Đúng) | U012-WB-01 |
| 12 | L126→L129 (Sai) | U012-WB-02, U012-WB-01 |
| 13 | L130→L131 (Đúng) | U012-WB-01 |
| 14 | L130→L133 (Sai) | U012-WB-02, U012-WB-01 |
| 15 | L143→L113 (Sai) | U012-WB-02 |
| 16 | L143→L144 (Đúng) | U012-WB-01 |
| 17 | L148→L149 (lặp) | U012-WB-02, U012-WB-01 |
| 18 | L148→L151 (thoát vòng lặp) | U012-WB-02, U012-WB-01 |
| 19 | L149→L148 (Sai) | U012-WB-02 |
| 20 | L149→L150 (Đúng) | U012-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U012-WB-01 | Kịch bản dựng trong test: deduplicates tracks failures and progress | assert progress_calls == [(1, 4), (2, 4), (3, 4), (4, 4)]; assert failures == 1; assert len(saved_mails) == 1; … (+6 assert) | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L115 (Đúng); L116→L117 (Đúng); L116→L119 (Sai); L120→L121 (Đúng); L120→L123 (Sai); L124→L125 (Đúng); L124→L126 (Sai); L126→L127 (Đúng); L126→L129 (Sai); L130→L131 (Đúng); L130→L133 (Sai); L143→L144 (Đúng); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L150 (Đúng) | Pass |
| U012-WB-02 | Kịch bản dựng trong test: without progress and save draft returning none | assert saved_mails == []; assert failures == 0 | L113→L114 (lặp); L113→L146 (thoát vòng lặp); L114→L116 (Sai); L116→L117 (Đúng); L120→L123 (Sai); L124→L126 (Sai); L126→L129 (Sai); L130→L133 (Sai); L143→L113 (Sai); L148→L149 (lặp); L148→L151 (thoát vòng lặp); L149→L148 (Sai) | Pass |

Test tương ứng (pytest node id):

- U012-WB-01: `Unit/bo_test_c2/test_U012_bulk_create_drafts.py::test_bulk_create_drafts_deduplicates_tracks_failures_and_progress`
- U012-WB-02: `Unit/bo_test_c2/test_U012_bulk_create_drafts.py::test_bulk_create_drafts_without_progress_and_save_draft_returning_none`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
