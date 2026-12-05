  67 |     def with_current_slots(self, event):
  68 |         if not event.current_schedule:
  69 |             return self
  70 |         return self.prefetch_related(
  71 |             models.Prefetch(
  72 |                 "slots",
  73 |                 queryset=event.current_schedule.talks.select_related("room"),
  74 |                 to_attr="_prefetched_current_slots",
  75 |             )
  76 |         )
