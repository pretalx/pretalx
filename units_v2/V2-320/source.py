  76 |     def count_filters(self, record):
  77 |         if not record.filters:
  78 |             return 0
  79 |         defaults = self.get_filter_defaults(record.table_class)
  80 |         return sum(
  81 |             1
  82 |             for param, values in record.filters.items()
  83 |             if _as_values(values) != defaults.get(param)
  84 |         )
