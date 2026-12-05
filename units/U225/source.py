  59 |     def get_object(self):
  60 |         schedule = None
  61 |         if self.version:
  62 |             with suppress(Exception):
  63 |                 schedule = (
  64 |                     self.request.event.schedules.filter(version__iexact=self.version)
  65 |                     .select_related("event")
  66 |                     .first()
  67 |                 )
  68 |         schedule = schedule or self.request.event.current_schedule
  69 |         if schedule:
  70 |             # make use of existing caches and prefetches
  71 |             schedule.event = self.request.event
  72 |         return schedule
