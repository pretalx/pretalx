 635 | @receiver(activitylog_object_link)
 636 | def default_activitylog_object_link(sender: Event, activitylog: ActivityLog, **kwargs):
 637 |     if not activitylog.content_object:
 638 |         return None
 639 |     text, url, link_text = activitylog_object_parts(activitylog)
 640 |     url_string = f'<a href="{url}">{link_text}</a>' if url else link_text
 641 |     if text or url_string.strip():
 642 |         return f"{text} {url_string}".strip()
