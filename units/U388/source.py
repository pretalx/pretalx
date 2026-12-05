 156 |     @cached_property
 157 |     def event(self):
 158 |         return self.submission.event if self.submission else self.schedule.event
