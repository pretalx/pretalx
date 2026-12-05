  98 |     def get(self, request, *args, **kwargs):
  99 |         name = self.exporter or kwargs["name"]
 100 |         schedule = self.schedule or request.event.wip_schedule
 101 |         response = get_schedule_exporter_content(request, name, schedule)
 102 |         if not response:
 103 |             raise Http404
 104 |         return response
