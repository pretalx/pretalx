 121 | @rules.predicate
 122 | def can_view_reviewer_names(user, obj):
 123 |     event = obj.event
 124 |     phase = event.active_review_phase
 125 |     if not phase:
 126 |         return False
 127 |     if phase.can_see_reviewer_names:
 128 |         return True
 129 |     return False
