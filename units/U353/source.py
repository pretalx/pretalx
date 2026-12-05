 119 | def render_template_to_mail(
 120 |     template, *, locale=None, safe_extra_context=None, context_kwargs=None
 121 | ):
 122 |     """The canonical, safe way to construct QueuedMail objects from a
 123 |     persisted :class:`MailTemplate`. Returns an unsaved
 124 |     :class:`QueuedMail` with ``to`` / ``to_speakers`` unset; the caller picks
 125 |     :func:`~pretalx.mail.domain.queue.save_draft`,
 126 |     :func:`~pretalx.mail.domain.send.send_draft`, or
 127 |     :func:`~pretalx.mail.domain.send.send_transient` next.
 128 | 
 129 |     For ad-hoc content not backed by a saved template (system mails,
 130 |     on-the-fly invitations), use :func:`render_to_mail` directly.
 131 |     """
 132 |     if template._state.adding:
 133 |         raise ValueError(
 134 |             "render_template_to_mail requires a saved MailTemplate; "
 135 |             "use render_to_mail for ad-hoc subject/text strings."
 136 |         )
 137 |     mail = render_to_mail(
 138 |         subject_template=template.subject,
 139 |         text_template=template.text,
 140 |         event=template.event,
 141 |         locale=locale,
 142 |         safe_extra_context=safe_extra_context,
 143 |         context_kwargs=context_kwargs,
 144 |     )
 145 |     mail.template = template
 146 |     mail.reply_to = template.reply_to
 147 |     mail.bcc = template.bcc
 148 |     return mail
