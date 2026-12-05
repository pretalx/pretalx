 474 |     def clean(self):
 475 |         data = super().clean()
 476 |         start = data.get("start")
 477 |         end = data.get("end")
 478 |         room = data.get("room")
 479 |         try:
 480 |             validate_slot_time_range(start=start, end=end)
 481 |         except forms.ValidationError as exc:
 482 |             self.add_error("end", exc)
 483 |         if room and not start:
 484 |             self.add_error(
 485 |                 "room",
 486 |                 forms.ValidationError(
 487 |                     _(
 488 |                         "You cannot assign a room without setting the start time as well."
 489 |                     )
 490 |                 ),
 491 |             )
 492 |         if start and not room:
 493 |             self.add_error(
 494 |                 "start",
 495 |                 forms.ValidationError(
 496 |                     _("You cannot set a start time without assigning the room as well.")
 497 |                 ),
 498 |             )
 499 |         return data
