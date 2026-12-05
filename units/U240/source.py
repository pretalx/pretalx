  37 | def build_session_mail_task_data(*, template, recipient_contexts, skip_queue=False):
  38 |     recipients = []
  39 |     for ctx in recipient_contexts:
  40 |         entry = {"speaker_id": ctx["speaker"].pk}
  41 |         if submission := ctx.get("submission"):
  42 |             entry["submission_id"] = submission.pk
  43 |         if slot := ctx.get("slot"):
  44 |             entry["slot_id"] = slot.pk
  45 |         recipients.append(entry)
  46 | 
  47 |     return {
  48 |         "template_id": template.pk,
  49 |         "recipients": recipients,
  50 |         "skip_queue": skip_queue,
  51 |     }
