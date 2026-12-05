  64 |     @property
  65 |     def config(self):
  66 |         return {
  67 |             "table": self.table,
  68 |             "columns": list(self.columns or []),
  69 |             "ordering": list(self.ordering or []),
  70 |             "filters": dict(self.filters or {}),
  71 |             "serializer": self.serializer,
  72 |             "serializer_options": dict(self.serializer_options or {}),
  73 |         }
