  28 | @rules.predicate
  29 | def is_only_reviewer(user, obj):
  30 |     """Check if the reviewer has submission permissions beyond their
  31 |     reviewer permissions. Ignores event settings permissions."""
  32 |     if not user or user.is_anonymous:
  33 |         return False
  34 |     permissions = user.get_permissions_for_event(obj.event)
  35 |     return "is_reviewer" in permissions and "can_change_submissions" not in permissions
