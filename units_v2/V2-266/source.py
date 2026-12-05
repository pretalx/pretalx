 263 |     def configure_export(self, columns, ordering=None):
 264 |         self.for_export = True
 265 |         self._set_columns(columns or self.default_export_columns)
 266 |         self._prefetch_column_data()
 267 |         ordering = self._validate_ordering(list(ordering or []))
 268 |         if ordering:
 269 |             self.data.data = self._apply_ordering(self.data.data, ordering)
 270 |             self._order_by = OrderByTuple(ordering)
 271 |             self._ordering_applied = True
