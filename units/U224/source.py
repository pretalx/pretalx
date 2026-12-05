  38 | @rules.predicate
  39 | def is_agenda_visible(user, event):
  40 |     event = event.event
  41 |     return bool(
  42 |         event
  43 |         and event.is_public
  44 |         and event.get_feature_flag("show_schedule")
  45 |         and event.current_schedule
  46 |     )
