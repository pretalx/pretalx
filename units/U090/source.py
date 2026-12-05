 305 |     @tables.Table.order_by.setter
 306 |     def order_by(self, value):
 307 |         """Override order_by setter to prevent django_tables2 from re-ordering.
 308 | 
 309 |         After our configure() method applies custom multi-column ordering, we set
 310 |         _ordering_applied=True. This prevents RequestConfig from triggering the
 311 |         default ordering mechanism which doesn't handle function-based columns
 312 |         correctly in multi-column scenarios.
 313 |         """
 314 |         if self._ordering_applied:
 315 |             # Don't re-order - just update the display value for sort indicators.
 316 |             order_by = value or ()
 317 |             order_by = order_by.split(",") if isinstance(order_by, str) else order_by
 318 |             valid = []
 319 |             for alias in order_by:
 320 |                 name = OrderBy(alias).bare
 321 |                 if name in self.columns and self.columns[name].orderable:
 322 |                     valid.append(alias)
 323 |             # Preserve the lower sort levels if we only received a primary sort
 324 |             if len(valid) == 1 and len(self._order_by) >= 2:
 325 |                 seen = {OrderBy(valid[0]).bare}
 326 |                 for level in self._order_by[1:]:
 327 |                     name = OrderBy(level).bare
 328 |                     if name not in seen:
 329 |                         valid.append(str(level))
 330 |                         seen.add(name)
 331 |                 valid = valid[:MAX_SORT_LEVELS]
 332 |             self._order_by = OrderByTuple(valid)
 333 |         else:
 334 |             # Use parent's setter which includes ordering
 335 |             tables.Table.order_by.fset(self, value)
