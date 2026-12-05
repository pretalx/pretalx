 175 | def send_outbox_mails(*, event, mail_pks, requestor=None, progress=None):
 176 |     """Send each DRAFT mail in ``mail_pks``.
 177 |     ``progress`` is an optional ``(current, total)`` callback.
 178 |     """
 179 |     mails = list(
 180 |         event.queued_mails.filter(
 181 |             pk__in=mail_pks, state=QueuedMailStates.DRAFT
 182 |         ).select_related("event")
 183 |     )
 184 |     total = len(mails)
 185 | 
 186 |     for i, mail in enumerate(mails):
 187 |         try:
 188 |             send_draft(mail, requestor=requestor)
 189 |         except Exception:
 190 |             logger.exception("Failed to send mail %d", mail.pk)
 191 |         if progress:
 192 |             progress(i + 1, total)
 193 | 
 194 |     return {"count": total}
