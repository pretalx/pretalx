  72 |     def get_prev_url(self, request):
  73 |         prev = self.get_prev_applicable(request)
  74 |         if prev:
  75 |             return prev.get_step_url(request, query={"draft": False})
