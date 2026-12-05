  66 | @rules.predicate
  67 | def is_speaker(user, obj):
  68 |     obj = getattr(obj, "submission", obj)
  69 |     if not obj or obj._state.adding or user.is_anonymous:
  70 |         return False
  71 |     return any(s.user_id == user.pk for s in obj.speakers.all())
