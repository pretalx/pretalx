  17 | @app.task(name="pretalx.agenda.export_schedule_html")
  18 | def task_export_schedule_html(*, event_id, cached_file_id=None):
  19 |     from pretalx.agenda.html_export import export_event_html, get_export_zip_path  # noqa: PLC0415 -- slow import
  20 |     from pretalx.common.models.file import CachedFile  # noqa: PLC0415 -- leaf
  21 |     from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
  22 | 
  23 |     with scopes_disabled():
  24 |         event = (
  25 |             Event.objects.prefetch_related("submissions").filter(pk=event_id).first()
  26 |         )
  27 |     if not event:
  28 |         LOGGER.error("Could not find Event ID %s for export.", event_id)
  29 |         return None
  30 | 
  31 |     with scope(event=event):
  32 |         if not event.current_schedule:
  33 |             LOGGER.error(
  34 |                 "Event %s could not be exported: it has no schedule.", event.slug
  35 |             )
  36 |             return None
  37 | 
  38 |     cached_file = CachedFile.objects.filter(id=cached_file_id).first()
  39 |     if cached_file_id and not cached_file:
  40 |         LOGGER.error("CachedFile %s could not be found.", cached_file_id)
  41 |         return None
  42 | 
  43 |     export_event_html(event, as_zip=True)
  44 | 
  45 |     if cached_file:
  46 |         zip_path = get_export_zip_path(event)
  47 |         try:
  48 |             with zip_path.open("rb") as f:
  49 |                 cached_file.file.save(cached_file.filename, File(f))
  50 |             zip_path.unlink(missing_ok=True)
  51 |         except FileNotFoundError:
  52 |             LOGGER.exception("Export zip not found at %s", zip_path)
  53 |             return None
  54 |         return cached_file_id
