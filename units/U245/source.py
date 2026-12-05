 147 | @app.task(bind=True, name="pretalx.mail.generate_mails")
 148 | def task_create_mails_for_template(
 149 |     self, *, template_id, recipients, skip_queue=False, **kwargs
 150 | ):
 151 |     """Generate (and optionally send) emails from a template for a list of recipients.
 152 | 
 153 |     ``**kwargs`` swallows legacy parameters from in-flight tasks queued by
 154 |     older deploys (notably ``event_id``); drop in 2027.
 155 |     """
 156 |     from pretalx.mail.domain.queue import bulk_create_drafts  # noqa: PLC0415 -- leaf
 157 |     from pretalx.mail.domain.send import send_draft  # noqa: PLC0415 -- leaf
 158 |     from pretalx.mail.models import MailTemplate  # noqa: PLC0415 -- leaf
 159 | 
 160 |     template = MailTemplate.objects.with_scopes_disabled().get(pk=template_id)
 161 | 
 162 |     with scope(event=template.event):
 163 |         saved_mails, render_failures = bulk_create_drafts(
 164 |             template, recipients, progress=partial(progress_callback, self)
 165 |         )
 166 |         if skip_queue:
 167 |             for mail in saved_mails:
 168 |                 try:
 169 |                     send_draft(mail)
 170 |                 except Exception:
 171 |                     logger.exception("Failed to send mail %d", mail.pk)
 172 | 
 173 |     return {
 174 |         "count": len(saved_mails),
 175 |         "render_failures": render_failures,
 176 |         "skip_queue": skip_queue,
 177 |     }
