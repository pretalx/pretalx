  39 | def mail_backend_for_event(event, force_custom: bool = False) -> BaseEmailBackend:
  40 |     """Resolve the SMTP backend ``event`` should send through.
  41 | 
  42 |     Returns the event's :class:`CustomSMTPBackend` when its mail settings
  43 |     opt in (or ``force_custom`` is set, used by the SMTP-test view), and
  44 |     the global Django backend otherwise.
  45 |     """
  46 |     if event.mail_settings["smtp_use_custom"] or force_custom:
  47 |         return CustomSMTPBackend(
  48 |             # 600s is the longest client timeout in RFC 5321 §4.5.3.2
  49 |             timeout=10 if force_custom else 600,
  50 |             host=event.mail_settings["smtp_host"],
  51 |             port=event.mail_settings["smtp_port"],
  52 |             username=event.mail_settings["smtp_username"],
  53 |             password=event.mail_settings["smtp_password"],
  54 |             use_tls=event.mail_settings["smtp_use_tls"],
  55 |             use_ssl=event.mail_settings["smtp_use_ssl"],
  56 |         )
  57 |     return mailers.default
