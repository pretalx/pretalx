  37 | def get_full_notifications(speaker, event):
  38 |     """Builds a notification dict for a speaker, pretending that the current
  39 |     schedule version is the first one. That is, all talks will be included
  40 |     in the create section."""
  41 |     if not event.current_schedule or speaker is None:
  42 |         return {"create": [], "update": []}
  43 |     return {
  44 |         "create": event.current_schedule.scheduled_talks.filter(
  45 |             submission__speakers=speaker
  46 |         ),
  47 |         "update": [],
  48 |     }
