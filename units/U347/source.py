 704 |     def get_table_kwargs(self):
 705 |         kwargs = super().get_table_kwargs()
 706 |         kwargs["event"] = getattr(self.request, "event", None)
 707 |         kwargs["user"] = getattr(self.request, "user", None)
 708 |         if filterset := getattr(self, "filterset", None):
 709 |             kwargs["filterset"] = filterset
 710 |         return kwargs
