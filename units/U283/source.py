  66 | @rules.predicate
  67 | def can_change_any_organiser_settings(user, obj):
  68 |     return user.is_administrator or any(
  69 |         team.can_change_organiser_settings for team in user.cached_teams
  70 |     )
