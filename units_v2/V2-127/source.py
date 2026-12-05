  11 | @rules.predicate
  12 | def are_featured_submissions_visible(user, event):
  13 |     show_featured = event.get_feature_flag("show_featured")
  14 |     if not event.is_public or show_featured == "never":
  15 |         return False
  16 |     if show_featured == "always":
  17 |         return True
  18 |     return (not is_agenda_visible(user, event)) or not event.current_schedule
