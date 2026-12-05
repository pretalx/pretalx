 289 |     def get_events_with_any_permission(self):
 290 |         if self.is_administrator:
 291 |             return Event.objects.all()
 292 | 
 293 |         if "teams" in getattr(self, "_prefetched_objects_cache", {}):
 294 |             events = {}
 295 |             for team in self.teams.all():
 296 |                 if team.all_events:
 297 |                     for event in team.organiser.events.all():
 298 |                         events[event.pk] = event
 299 |                 else:
 300 |                     for event in team.limit_events.all():
 301 |                         events[event.pk] = event
 302 |             return events.values()
 303 | 
 304 |         return Event.objects.filter(
 305 |             models.Q(
 306 |                 organiser_id__in=self.teams.filter(all_events=True).values_list(
 307 |                     "organiser", flat=True
 308 |                 )
 309 |             )
 310 |             | models.Q(id__in=self.teams.values_list("limit_events__id", flat=True))
 311 |         )
