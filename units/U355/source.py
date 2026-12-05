  13 | @receiver(signal=periodic_task)
  14 | @minimum_interval(minutes_after_success=15)
  15 | def expire_stale_mails_periodic(sender, **kwargs):
  16 |     from pretalx.mail.domain.queue import expire_stale_queued_mails  # noqa: PLC0415 -- receiver
  17 | 
  18 |     count = expire_stale_queued_mails()
  19 |     if count:
  20 |         logger.warning("Expired %d stale queued mails", count)
