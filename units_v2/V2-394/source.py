 597 |     @cached_property
 598 |     def does_accept_feedback(self):
 599 |         slot = self.slot
 600 |         if slot and slot.start:
 601 |             return slot.start < now()
 602 |         return False
