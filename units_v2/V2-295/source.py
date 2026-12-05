 192 |     @cached_property
 193 |     def events(self):
 194 |         if self.all_events:
 195 |             return self.organiser.events.all()
 196 |         return self.limit_events.all()
