 111 | def send_transient(mail, *, force_global_backend: bool = False) -> None:
 112 |     """Fire-and-forget delivery of an unsaved :class:`QueuedMail`. No
 113 |     row, no signals, no log entry.
 114 | 
 115 |     Async — renders the body synchronously and schedules
 116 |     :func:`task_send_transient`, which calls
 117 |     :func:`pretalx.mail.domain.smtp.deliver_payload`. The worker uses
 118 |     ``mail.event``'s SMTP for delivery, unless ``force_global_backend=True``
 119 |     (system mails: pin to global so delivery survives a broken event SMTP).
 120 |     Caller must set ``mail.to`` first. A broker outage is logged and
 121 |     swallowed; the in-memory ``mail.sent`` / ``mail.state`` flip is
 122 |     best-effort only.
 123 |     """
 124 |     if not mail._state.adding:
 125 |         raise RuntimeError("send_transient must not be called on a persisted mail")
 126 | 
 127 |     assert_rendered(mail.subject, mail.text, mail.text_html)
 128 | 
 129 |     recipients = to_recipients(mail.to)
 130 |     if not recipients:
 131 |         raise ValueError("send_transient called with empty mail.to")
 132 | 
 133 |     event = None if force_global_backend else mail.event
 134 |     try:
 135 |         mail_tasks.task_send_transient.apply_async(
 136 |             kwargs={
 137 |                 "to": recipients,
 138 |                 "subject": mail.prefixed_subject,
 139 |                 "body": delivery_text(mail),
 140 |                 "html": delivery_html(mail),
 141 |                 "reply_to": to_recipients(mail.reply_to),
 142 |                 "event_id": event.pk if event else None,
 143 |                 "cc": to_recipients(mail.cc),
 144 |                 "bcc": to_recipients(mail.bcc),
 145 |                 "attachments": mail.attachments,
 146 |             },
 147 |             ignore_result=True,
 148 |         )
 149 |     except (OSError, OperationalError):
 150 |         logger.exception("Failed to queue transient mail to %s", recipients)
 151 |         return
 152 |     mail.sent = now()
 153 |     mail.state = QueuedMailStates.SENT
