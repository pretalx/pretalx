 180 | @app.task(bind=True, name="pretalx.mail.send_outbox_mails")
 181 | def task_send_outbox_mails(self, *, event_id, mail_pks, requestor_id=None):
 182 |     """Send a batch of queued mails from the outbox."""
 183 |     from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
 184 |     from pretalx.mail.domain.queue import send_outbox_mails  # noqa: PLC0415 -- leaf
 185 |     from pretalx.person.models import User  # noqa: PLC0415 -- leaf
 186 | 
 187 |     with scopes_disabled():
 188 |         event = Event.objects.get(pk=event_id)
 189 |         requestor = (
 190 |             User.objects.filter(pk=requestor_id).first() if requestor_id else None
 191 |         )
 192 | 
 193 |     with scope(event=event):
 194 |         return send_outbox_mails(
 195 |             event=event,
 196 |             mail_pks=mail_pks,
 197 |             requestor=requestor,
 198 |             progress=partial(progress_callback, self),
 199 |         )
