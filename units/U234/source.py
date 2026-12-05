 361 |     @property
 362 |     def current_ordering(self):
 363 |         if not self.order_by:
 364 |             return []
 365 |         result = []
 366 |         for field in self.order_by:
 367 |             if field.startswith("-"):
 368 |                 result.append({"column": field[1:], "direction": "desc"})
 369 |             else:
 370 |                 result.append({"column": field, "direction": "asc"})
 371 |         return result
