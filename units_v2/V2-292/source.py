 424 |     def get_queryset(self):
 425 |         if not hasattr(self, "_queryset"):
 426 |             self._queryset = super().get_queryset().filter(role=self.role)
 427 |         return self._queryset
