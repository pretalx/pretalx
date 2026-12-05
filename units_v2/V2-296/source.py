  31 | @receiver(signal=periodic_task)
  32 | @minimum_interval(minutes_after_success=15)
  33 | def clean_cached_files(sender, **kwargs):
  34 |     from pretalx.common.models.file import CachedFile  # noqa: PLC0415 -- receiver
  35 | 
  36 |     for cf in CachedFile.objects.filter(expires__lt=now()):
  37 |         cf.delete()
