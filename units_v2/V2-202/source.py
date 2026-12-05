  18 |     def get_object(self, request, *args, **kwargs):
  19 |         if not request.user.has_perm("schedule.list_schedule", request.event):
  20 |             raise Http404
  21 |         return request.event
