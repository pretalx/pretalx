  94 | def update_review_phase(event):
  95 |     """Advance ``event`` to the next review phase if the current one has
  96 |     ended (or has not started yet).
  97 | 
  98 |     Returns the now-active phase, or ``None`` when no phase is active.
  99 |     """
 100 |     _now = now()
 101 |     phase = event.active_review_phase
 102 |     if phase:
 103 |         if _is_within_window(phase, _now):
 104 |             return phase
 105 |         phase.is_active = False
 106 |         phase.save()
 107 |     next_phase = next(
 108 |         (p for p in event.review_phases.all() if _is_within_window(p, _now)), None
 109 |     )
 110 |     if next_phase:
 111 |         activate_review_phase(next_phase)
 112 |         return next_phase
