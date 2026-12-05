 240 |     @cached_property
 241 |     def export_columns(self):
 242 |         return [
 243 |             column
 244 |             for column in self.columns
 245 |             if not column.column.exclude_from_export
 246 |             and column.name not in ("pk", "actions", "code")
 247 |         ]
