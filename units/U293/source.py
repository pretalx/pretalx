 822 |     @cached_property
 823 |     def form_type(self):
 824 |         direction = self.request.GET.get("direction")
 825 |         if not direction or direction not in ("reviewer", "submission"):
 826 |             return "reviewer"
 827 |         return direction
