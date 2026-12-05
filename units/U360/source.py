  36 | @receiver(html_below_session_pages, dispatch_uid="html_above_sessions_settings")
  37 | def add_html_below_session_pages(sender, request, submission, **kwargs):
  38 |     from pretalx.common.templatetags.rich_text import rich_text  # noqa: PLC0415 -- receiver
  39 | 
  40 |     text = request.event.display_settings.get("texts", {}).get(
  41 |         "agenda_session_below", ""
  42 |     )
  43 |     if text:
  44 |         return rich_text(text)
  45 |     return ""
