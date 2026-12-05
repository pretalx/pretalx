 336 |     @property
 337 |     def action_text(self):
 338 |         current_slots = self.object.current_slots
 339 |         has_scheduled_slots = current_slots is not None and current_slots.exists()
 340 |         if has_scheduled_slots:
 341 |             return _(
 342 |                 "This session is part of the current schedule. All its schedule "
 343 |                 "slots will also be deleted. You may want to set it to the "
 344 |                 '"withdrawn" state instead.'
 345 |             )
 346 |         return phrases.base.delete_warning
