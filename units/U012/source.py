  62 | def bulk_create_drafts(template, recipients, *, progress=None):
  63 |     """Bulk-render the template over recipient data, collapsing
  64 |     identical (speaker, subject, text) tuples and saving unique
  65 |     emails as draft.
  66 | 
  67 |     Returns (saved_mails, render_failures).
  68 |     """
  69 |     event = template.event
  70 | 
  71 |     speaker_ids = {r["speaker_id"] for r in recipients if "speaker_id" in r}
  72 |     speakers_by_id = {
  73 |         s.pk: s
  74 |         for s in SpeakerProfile.objects.filter(
  75 |             pk__in=speaker_ids, event=event
  76 |         ).select_related("user", "event")
  77 |     }
  78 |     user_ids = {r["user_id"] for r in recipients if "speaker_id" not in r}
  79 |     speakers_by_user_id = {
  80 |         s.user_id: s
  81 |         for s in SpeakerProfile.objects.filter(
  82 |             user_id__in=user_ids, event=event
  83 |         ).select_related("user", "event")
  84 |     }
  85 | 
  86 |     sub_ids = {r["submission_id"] for r in recipients if "submission_id" in r}
  87 |     subs_by_id = {
  88 |         s.pk: s
  89 |         for s in Submission.objects.filter(pk__in=sub_ids, event=event).select_related(
  90 |             "track", "submission_type", "event"
  91 |         )
  92 |     }
  93 | 
  94 |     slot_ids = {r["slot_id"] for r in recipients if "slot_id" in r}
  95 |     slots_by_id = {
  96 |         s.pk: s
  97 |         for s in TalkSlot.objects.filter(
  98 |             pk__in=slot_ids, schedule__event=event
  99 |         ).select_related(
 100 |             "submission",
 101 |             "submission__event",
 102 |             "submission__track",
 103 |             "submission__submission_type",
 104 |             "schedule",
 105 |             "room",
 106 |         )
 107 |     }
 108 | 
 109 |     total = len(recipients)
 110 |     render_failures = 0
 111 |     dedup_groups = {}
 112 | 
 113 |     for i, entry in enumerate(recipients):
 114 |         if progress:
 115 |             progress(i + 1, total)
 116 |         if speaker_id := entry.get("speaker_id"):
 117 |             speaker = speakers_by_id.get(speaker_id)
 118 |         else:
 119 |             speaker = speakers_by_user_id.get(entry["user_id"])
 120 |         if speaker is None:
 121 |             continue
 122 | 
 123 |         context = {"user": Recipient(speaker)}
 124 |         if submission_id := entry.get("submission_id"):
 125 |             context["submission"] = subs_by_id.get(submission_id)
 126 |         if slot_id := entry.get("slot_id"):
 127 |             context["slot"] = slots_by_id.get(slot_id)
 128 | 
 129 |         locale = speaker.effective_locale
 130 |         if submission := context.get("submission"):
 131 |             locale = submission.get_email_locale(locale)
 132 | 
 133 |         try:
 134 |             mail = render_template_to_mail(
 135 |                 template, locale=locale, context_kwargs=context
 136 |             )
 137 |         except SendMailException:
 138 |             render_failures += 1
 139 |             continue
 140 | 
 141 |         key = (speaker, mail.subject, mail.text)
 142 |         _, submissions = dedup_groups.setdefault(key, (mail, []))
 143 |         if submission := context.get("submission"):
 144 |             submissions.append(submission)
 145 | 
 146 |     saved_mails = []
 147 |     with transaction.atomic():
 148 |         for (speaker, _, _), (mail, submissions) in dedup_groups.items():
 149 |             if save_draft(mail, to_speakers=[speaker], submissions=submissions):
 150 |                 saved_mails.append(mail)
 151 |     return saved_mails, render_failures
