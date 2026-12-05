 102 | def resolve_envelope(event, reply_to):
 103 |     """Return ``(sender, reply_to, backend)`` for an outgoing message.
 104 | 
 105 |     ``event`` may be ``None`` for system mails. ``reply_to`` may be a list, a
 106 |     comma-separated string, or falsy; this normalises it to a list and fills in
 107 |     the event default when appropriate.
 108 |     """
 109 |     reply_to = reply_to.split(",") if isinstance(reply_to, str) else (reply_to or [])
 110 |     reply_to = [addr for addr in reply_to if addr]
 111 | 
 112 |     if event is None:
 113 |         return (_format_email(settings.MAIL_FROM, "pretalx"), reply_to, mailers.default)
 114 | 
 115 |     backend = mail_backend_for_event(event)
 116 |     sender = settings.MAIL_FROM
 117 |     if event.mail_settings["smtp_use_custom"]:
 118 |         sender = event.mail_settings["mail_from"] or sender
 119 | 
 120 |     reply_to = reply_to or event.mail_settings["reply_to"]
 121 |     if not reply_to and sender == settings.MAIL_FROM:
 122 |         reply_to = event.email
 123 |     if isinstance(reply_to, str):
 124 |         reply_to = [_format_email(reply_to, str(event.name))]
 125 | 
 126 |     sender = formataddr((str(event.name), parseaddr(sender)[1]))
 127 |     return sender, reply_to, backend
