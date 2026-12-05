 113 |     @cached_property
 114 |     def previous_schedule(self):
 115 |         queryset = self.event.schedules.exclude(pk=self.pk)
 116 |         if self.published:
 117 |             queryset = queryset.filter(published__lt=self.published)
 118 |         return queryset.order_by("-published").first()
