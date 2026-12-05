  84 | @rules.predicate
  85 | def can_be_removed(user, obj):
  86 |     if not obj:
  87 |         return obj
  88 |     if obj.state != SubmissionStates.DRAFT:
  89 |         return True
  90 |     return False
