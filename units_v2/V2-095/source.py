 331 | def submissions_for_reviewer(queryset, event, user):
 332 |     if user.is_anonymous or "is_reviewer" not in user.get_permissions_for_event(event):
 333 |         return event.submissions.none()
 334 |     if not (phase := event.active_review_phase):
 335 |         queryset = event.submissions.none()
 336 |     queryset = queryset.exclude(speakers__user=user)
 337 |     queryset = annotate_assigned_reviews(queryset, event, user)
 338 |     if phase and phase.proposal_visibility == "assigned":
 339 |         return queryset.filter(is_assigned__gte=1)
 340 |     reviewer_tracks = user.get_reviewer_tracks(event)
 341 |     if reviewer_tracks is not None:
 342 |         queryset = queryset.filter(track__in=reviewer_tracks)
 343 |     return queryset
