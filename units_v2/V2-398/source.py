 132 | @rules.predicate
 133 | def can_view_reviews(user, obj):
 134 |     if can_view_all_reviews(user, obj):
 135 |         return True
 136 |     phase = obj.event.active_review_phase
 137 |     submission = getattr(obj, "submission", obj)
 138 |     return bool(
 139 |         phase
 140 |         and phase.can_see_other_reviews == "after_review"
 141 |         and submission.reviews.filter(user=user).exists()
 142 |     )
