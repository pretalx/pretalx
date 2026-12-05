  61 | def render_to_mail(
  62 |     *,
  63 |     subject_template,
  64 |     text_template,
  65 |     event=None,
  66 |     locale=None,
  67 |     safe_extra_context=None,
  68 |     context_kwargs=None,
  69 | ):
  70 |     """Render raw subject/text strings against the placeholder context
  71 |     and return an unsaved :class:`QueuedMail`. Use this for ad-hoc
  72 |     content (system mails, on-the-fly invitations); for organiser-managed
  73 |     :class:`MailTemplate`s, prefer :func:`render_template_to_mail`.
  74 | 
  75 |     ``event`` may be ``None`` for global system mails (password resets,
  76 |     organiser team invites). If set, it is injected into the context.
  77 | 
  78 |     Recipient and envelope fields (``to``, ``reply_to``, ``bcc``,
  79 |     ``template``) are not rendering inputs and are left for the caller
  80 |     to set on the returned mail before persisting or dispatching.
  81 |     """
  82 |     context_kwargs = {**(context_kwargs or {}), "event": event}
  83 |     with override(locale):
  84 |         context = get_mail_context(
  85 |             safe_extra_context=safe_extra_context, **context_kwargs
  86 |         )
  87 |         try:
  88 |             subject = format_map(subject_template, context, mode=MODE_PLAIN)
  89 |             text = format_map(text_template, context, mode=MODE_PLAIN)
  90 |             text_html = render_mail_body(
  91 |                 format_map(text_template, context, mode=MODE_HTML)
  92 |             )
  93 |         except KeyError as e:
  94 |             raise SendMailException(
  95 |                 f"Experienced KeyError when rendering email text: {e!s}"
  96 |             ) from e
  97 | 
  98 |         subject = FormattedString(truncate_subject(subject))
  99 | 
 100 |         return QueuedMail(
 101 |             event=event, subject=subject, text=text, text_html=text_html, locale=locale
 102 |         )
