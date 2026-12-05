 796 |     def get_reverse_kwargs(self, *args, **kwargs):
 797 |         result = super().get_reverse_kwargs(*args, **kwargs)
 798 |         if self.event:
 799 |             result["event"] = self.event.slug
 800 |         elif self.organiser:
 801 |             result["organiser"] = self.organiser.slug
 802 |         return result
