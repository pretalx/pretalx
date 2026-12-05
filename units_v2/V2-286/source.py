 452 | def activate_event(event, *, user, request=None):
 453 |     """Returns a ``(exceptions, extra_messages)`` tuple. ``exceptions`` is
 454 |     non-empty iff activation was vetoed; ``extra_messages`` is a list of
 455 |     plain-string plugin responses to display alongside the success.
 456 |     """
 457 |     exceptions, extra_messages = activation_blockers(
 458 |         event, check=False, request=request
 459 |     )
 460 |     if exceptions:
 461 |         return exceptions, []
 462 |     event.is_public = True
 463 |     event.save()
 464 |     event.log_action("pretalx.event.activate", person=user, orga=True, data={})
 465 |     return [], extra_messages
