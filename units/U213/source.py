   7 | @rules.predicate
   8 | def can_view_speaker_names(user, obj):
   9 |     """ONLY in use with users who don't have change permissions."""
  10 |     from pretalx.event.domain.queries.team import user_reviewer_teams_in_event  # noqa: PLC0415 -- predicate
  11 | 
  12 |     event = obj.event
  13 |     reviewer_teams = user_reviewer_teams_in_event(user, event)
  14 |     if reviewer_teams and all(team.force_hide_speaker_names for team in reviewer_teams):
  15 |         return False
  16 |     return bool(
  17 |         event.active_review_phase and event.active_review_phase.can_see_speaker_names
  18 |     )
