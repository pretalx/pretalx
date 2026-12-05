 408 | def apply_timezone_edit(event, old_event):
 409 |     """React to an organiser changing the event's timezone, preserving the
 410 |     apparent local time of every scheduled session. Includes historical data.
 411 |     """
 412 |     first_slot = event.wip_schedule.talks.filter(start__isnull=False).first()
 413 |     if not first_slot:
 414 |         return
 415 | 
 416 |     old_start = _make_naive(first_slot.start.astimezone(old_event.tz))
 417 |     new_start = _make_naive(first_slot.start.astimezone(event.tz))
 418 | 
 419 |     delta = old_start - new_start
 420 |     if delta:
 421 |         _move_slots(event, delta, past=True)
