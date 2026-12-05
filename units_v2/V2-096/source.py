 383 | def send_state_mail(submission):
 384 |     """Queue the per-state notification mail for accept/reject."""
 385 |     match submission.state:
 386 |         case SubmissionStates.ACCEPTED:
 387 |             role = MailTemplateRoles.SUBMISSION_ACCEPT
 388 |         case SubmissionStates.REJECTED:
 389 |             role = MailTemplateRoles.SUBMISSION_REJECT
 390 |         case _:
 391 |             return
 392 | 
 393 |     template = mail_template_by_role(submission.event, role)
 394 |     for speaker in submission.sorted_speakers:
 395 |         # Managed speakers cannot use confirmation links or even see
 396 |         # rejected proposals, so they are skipped.
 397 |         if not speaker.user_id:
 398 |             continue
 399 |         mail = render_template_to_mail(
 400 |             template,
 401 |             locale=submission.get_email_locale(speaker.effective_locale),
 402 |             context_kwargs={"submission": submission, "user": Recipient(speaker)},
 403 |         )
 404 |         save_draft(mail, to_speakers=[speaker], submissions=[submission])
