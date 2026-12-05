 361 | def apply_date_edit(event, old_event):
 362 |     """React to an organiser editing the event's start/end date.
 363 | 
 364 |     Only affects the WIP schedule. Drops slots at the tail end if the event
 365 |     gets shorter.
 366 |     """
 367 |     if not event.wip_schedule.talks.filter(start__isnull=False).exists():
 368 |         return
 369 |     start_delta = event.date_from - old_event.date_from
 370 |     end_delta = event.date_to - old_event.date_to
 371 |     shortened = (event.date_to - event.date_from) < (
 372 |         old_event.date_to - old_event.date_from
 373 |     )
 374 | 
 375 |     if start_delta and end_delta:
 376 |         # The event was moved, and we will move all talks with it.
 377 |         _move_slots(event, start_delta)
 378 | 
 379 |     # Otherwise, the event got longer, no need to do anything.
 380 |     # We *could* move all talks towards the new start date, but I'm
 381 |     # not convinced that this is the actual use case.
 382 |     # I think it's more likely that people add a new day to the start.
 383 |     if shortened:
 384 |         # The event was shortened, de-schedule all talks outside the range
 385 |         event.wip_schedule.talks.filter(
 386 |             Q(start__date__gt=event.date_to) | Q(start__date__lt=event.date_from)
 387 |         ).update(start=None, end=None, room=None)
 388 |         Availability.objects.filter(
 389 |             Q(end__date__gt=event.date_to) | Q(start__date__lt=event.date_from),
 390 |             event=event,
 391 |         ).delete()
