  20 | @rules.predicate
  21 | def can_change_event_settings(user, obj):
  22 |     event = getattr(obj, "event", None)
  23 |     if not event or not obj or not user or user.is_anonymous:
  24 |         return False
  25 |     return check_team_permission(user, event, "can_change_event_settings")
