  65 |     def get_prev_applicable(self, request):
  66 |         previous_step = getattr(self, "_previous", None)
  67 |         if previous_step:
  68 |             if not previous_step.is_applicable(request):
  69 |                 return previous_step.get_prev_applicable(request)
  70 |             return previous_step
