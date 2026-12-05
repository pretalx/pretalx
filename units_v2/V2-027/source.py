 353 | def compute_signup_warnings(schedule) -> dict:
 354 |     result = {
 355 |         "signup_room_too_large": [],
 356 |         "signup_no_capacity": [],
 357 |         "signup_overfull": [],
 358 |         "signup_dropped_with_attendees": [],
 359 |     }
 360 |     no_capacity_slots = schedule.talks.filter(
 361 |         submission__isnull=False,
 362 |         submission__attendee_signup_capacity__isnull=True,
 363 |         room__isnull=False,
 364 |         room__capacity__isnull=True,
 365 |         start__isnull=False,
 366 |     ).select_related(
 367 |         "submission",
 368 |         "submission__event",
 369 |         "submission__submission_type",
 370 |         "submission__track",
 371 |         "room",
 372 |         "room__event",
 373 |     )
 374 |     no_capacity_slots = annotate_slot_requires_signup(no_capacity_slots).filter(
 375 |         _annotated_requires_signup=True
 376 |     )
 377 |     for slot in no_capacity_slots:
 378 |         result["signup_no_capacity"].append(
 379 |             {"submission": slot.submission, "slot": slot}
 380 |         )
 381 |     scheduled_slots = schedule.talks.filter(
 382 |         submission__isnull=False,
 383 |         room__isnull=False,
 384 |         start__isnull=False,
 385 |         room__capacity__isnull=False,
 386 |     ).select_related(
 387 |         "submission",
 388 |         "submission__event",
 389 |         "submission__submission_type",
 390 |         "submission__track",
 391 |         "room",
 392 |     )
 393 |     scheduled_slots = annotate_slot_confirmed_signup_count(
 394 |         annotate_slot_requires_signup(scheduled_slots)
 395 |     ).filter(_annotated_requires_signup=True)
 396 |     for slot in scheduled_slots:
 397 |         submission = slot.submission
 398 |         room_capacity = slot.room.capacity
 399 |         explicit_capacity = submission.attendee_signup_capacity
 400 |         current_capacity = (
 401 |             explicit_capacity if explicit_capacity is not None else room_capacity
 402 |         )
 403 |         signup_count = getattr(slot, "_annotated_confirmed_signup_count", 0)
 404 |         if room_capacity > current_capacity:
 405 |             result["signup_room_too_large"].append(
 406 |                 {
 407 |                     "submission": submission,
 408 |                     "slot": slot,
 409 |                     "room_capacity": room_capacity,
 410 |                     "current_capacity": current_capacity,
 411 |                 }
 412 |             )
 413 |         # The opposite case (room < capacity) is handled per-talk by
 414 |         # ``_signup_capacity_warnings`` so it appears in the editor.
 415 |         if signup_count > room_capacity:
 416 |             result["signup_overfull"].append(
 417 |                 {
 418 |                     "submission": submission,
 419 |                     "slot": slot,
 420 |                     "room_capacity": room_capacity,
 421 |                     "signup_count": signup_count,
 422 |                 }
 423 |             )
 424 |     previous = schedule.previous_schedule
 425 |     if previous:
 426 |         previous_submission_ids = set(
 427 |             previous.scheduled_talks.values_list("submission_id", flat=True)
 428 |         )
 429 |         current_submission_ids = set(
 430 |             schedule.talks.filter(
 431 |                 submission__isnull=False,
 432 |                 submission__state=SubmissionStates.CONFIRMED,
 433 |                 room__isnull=False,
 434 |                 start__isnull=False,
 435 |             ).values_list("submission_id", flat=True)
 436 |         )
 437 |         dropped_ids = previous_submission_ids - current_submission_ids
 438 |         if dropped_ids:
 439 |             dropped = annotate_confirmed_signup_count(
 440 |                 Submission.objects.filter(pk__in=dropped_ids).select_related("event")
 441 |             ).filter(_annotated_confirmed_signup_count__gt=0)
 442 |             for submission in dropped:
 443 |                 signup_count = getattr(
 444 |                     submission, "_annotated_confirmed_signup_count", 0
 445 |                 )
 446 |                 result["signup_dropped_with_attendees"].append(
 447 |                     {"submission": submission, "signup_count": signup_count}
 448 |                 )
 449 |     return result
