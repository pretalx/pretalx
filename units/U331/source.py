  61 |     @cached_property
  62 |     def json_data(self):
  63 |         # Kept for backwards compatibility, as well as to avoid None-checks
  64 |         return self.data or {}
