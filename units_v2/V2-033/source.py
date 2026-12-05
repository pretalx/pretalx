  53 | def send_draft(mail, *, requestor=None, orga: bool = True) -> None:
  54 |     """Hand a saved DRAFT :class:`QueuedMail` to the worker for delivery.
  55 | 
  56 |     Requires ``mail.pk``; for unsaved mails see :func:`send_transient`.
  57 |     """
  58 |     if mail._state.adding:
  59 |         raise RuntimeError("send_draft requires a persisted mail")
  60 | 
  61 |     if mail.state in (QueuedMailStates.SENT, QueuedMailStates.SENDING):
  62 |         raise ValidationError(
  63 |             _("This email has been sent already. It cannot be sent again.")
  64 |         )
  65 | 
  66 |     event = mail.event
  67 | 
  68 |     with transaction.atomic():
  69 |         if event:
  70 |             queuedmail_pre_send.send_robust(sender=event, mail=mail)
  71 | 
  72 |         if mail.sent is not None or mail.state in (
  73 |             QueuedMailStates.SENT,
  74 |             QueuedMailStates.SENDING,
  75 |         ):
  76 |             # A pre_send signal handler does the sending; nothing left to do.
  77 |             if mail.sent and mail.state != QueuedMailStates.SENT:
  78 |                 mail.state = QueuedMailStates.SENT
  79 |                 mail.save(update_fields=["state", "sent"])
  80 |             return
  81 | 
  82 |         mail.state = QueuedMailStates.SENDING
  83 |         mail.error_data = None
  84 |         mail.error_timestamp = None
  85 |         mail.save(update_fields=["state", "error_data", "error_timestamp"])
  86 | 
  87 |     # Dispatch outside the atomic block so the worker observes the
  88 |     # SENDING row instead of racing the commit. Do not move this back
  89 |     # inside the transaction.
  90 |     try:
  91 |         task_send_draft.apply_async(args=[mail.pk], ignore_result=True)
  92 |     except (OSError, OperationalError) as exc:
  93 |         mail.mark_failed(exc)
  94 |         return
  95 | 
  96 |     mail.log_action(
  97 |         "pretalx.mail.sent",
  98 |         person=requestor,
  99 |         orga=orga,
 100 |         data={
 101 |             "to_speakers": [
 102 |                 (speaker.pk, speaker.effective_email)
 103 |                 for speaker in mail.to_speakers.select_related("user")
 104 |             ]
 105 |         },
 106 |     )
 107 |     if event:
 108 |         queuedmail_post_send.send_robust(sender=event, mail=mail)
