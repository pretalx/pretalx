  92 |     def _is_configurable(self, name, column):
  93 |         if name in self.table.exempt_columns:
  94 |             return False
  95 |         inner = getattr(column, "column", column)
  96 |         if self.export:
  97 |             exclude = getattr(inner, "exclude_from_export", False)
  98 |             return not exclude and name != "code"
  99 |         return not getattr(inner, "export_only", False)
