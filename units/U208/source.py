 277 |     def _reflect_data_ordering(self):
 278 |         """Make sure sort order is shown in table headers."""
 279 |         query = getattr(getattr(self.data, "data", None), "query", None)
 280 |         ordering = list(getattr(query, "order_by", None) or ())
 281 |         if not ordering or str(ordering[-1]).lstrip("-") != "pk":
 282 |             return
 283 |         aliases = {
 284 |             bound_column.order_by_alias: bound_column.order_by
 285 |             for bound_column in self.columns
 286 |         }
 287 |         with suppress(StopIteration):
 288 |             self._order_by = OrderByTuple(next(segment(ordering[:-1], aliases)))
