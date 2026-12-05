 155 | @rules.predicate
 156 | def has_reviewer_access(user, obj):
 157 |     if not user or user.is_anonymous:
 158 |         return False
 159 |     obj = getattr(obj, "submission", obj)
 160 |     try:
 161 |         event = getattr(obj, "event", None)
 162 |     except (AttributeError, ObjectDoesNotExist):
 163 |         return False
 164 |     if (
 165 |         not event
 166 |         or not event.active_review_phase
 167 |         or "is_reviewer" not in user.get_permissions_for_event(event)
 168 |     ):
 169 |         return False
 170 |     if event.active_review_phase.proposal_visibility == "all":
 171 |         reviewer_tracks = user.get_reviewer_tracks(event)
 172 |         if reviewer_tracks is None:
 173 |             return True
 174 |         return getattr(obj, "track_id", None) in reviewer_tracks
 175 |     return user in obj.assigned_reviewers.all()
