 817 |     def get_generic_permission_object(self):
 818 |         if self.event:
 819 |             return self.event
 820 |         return getattr(self.request, "organiser", None)
