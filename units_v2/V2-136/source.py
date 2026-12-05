  98 |     def get_queryset(self):
  99 |         if not self.event:
 100 |             return self.queryset
 101 |         current_schedule = (
 102 |             self.event.current_schedule.pk if self.event.current_schedule else None
 103 |         )
 104 |         if self.request.user.has_perm("schedule.orga_view_schedule", self.event):
 105 |             return self.event.schedules.all()
 106 |         return self.event.schedules.filter(pk=current_schedule)
