   8 | def validate_slot_within_event(value, *, event):
   9 |     if not value or not event:
  10 |         return
  11 |     if event.datetime_from and value < event.datetime_from:
  12 |         raise ValidationError(_("Scheduled times cannot be before the event starts."))
  13 |     if event.datetime_to and value > event.datetime_to:
  14 |         raise ValidationError(_("Scheduled times cannot be after the event ends."))
