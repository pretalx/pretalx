  25 | def save_draft(mail, *, to=None, to_speakers=None, submissions=None, attachments=None):
  26 |     """Persist a rendered QueuedMail as a DRAFT row in the outbox.
  27 | 
  28 |     Speakers without an effective email are excluded here. If the email
  29 |     is meant to be sent immediately, use pretalx.mail.domain.send.send_draft.
  30 |     """
  31 |     if to_speakers is not None:
  32 |         to_speakers = list(to_speakers)
  33 |         for speaker in to_speakers:
  34 |             if not speaker.effective_email:
  35 |                 speaker.log_action(
  36 |                     "pretalx.mail.skipped",
  37 |                     orga=True,
  38 |                     data={"subject": str(mail.subject)},
  39 |                 )
  40 |                 logger.warning(
  41 |                     "Dropping mail recipient %s: no effective email", speaker.code
  42 |                 )
  43 |         to_speakers = [s for s in to_speakers if s.effective_email]
  44 |     if to is not None:
  45 |         mail.to = to
  46 |     if not mail.to and not to_speakers:
  47 |         return None
  48 |     if attachments is not None:
  49 |         mail.attachments = attachments
  50 | 
  51 |     #  We use .add for related keys here. Safe because the mail is always
  52 |     #  created here (guaranteed by the force_insert). Using .set runs a +1
  53 |     #  membership query, which hurts badly in bulk mail sending.
  54 |     mail.save(force_insert=True)
  55 |     if to_speakers:
  56 |         mail.to_speakers.add(*to_speakers)
  57 |     if submissions:
  58 |         mail.submissions.add(*submissions)
  59 |     return mail
