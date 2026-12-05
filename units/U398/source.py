  13 | @rules.predicate
  14 | def reviewer_can_create_tags(user, obj):
  15 |     event = obj.event
  16 |     phase = event.active_review_phase
  17 |     if not phase:
  18 |         return False
  19 |     if phase.can_tag_submissions == "create_tags":
  20 |         return True
  21 |     return False
