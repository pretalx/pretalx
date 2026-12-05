  87 | @rules.predicate
  88 | def event_uses_feedback(user, event):
  89 |     event = getattr(event, "event", event)
  90 |     return event and event.get_feature_flag("use_feedback")
