 422 |     def _validate_ordering(self, ordering):
 423 |         if not ordering:
 424 |             return ordering
 425 |         sortable = self._get_sortable_column_names()
 426 |         valid_ordering = []
 427 |         seen_columns = set()
 428 |         for field in ordering:
 429 |             column_name = field.removeprefix("-")
 430 |             if column_name in sortable and column_name not in seen_columns:
 431 |                 valid_ordering.append(field)
 432 |                 seen_columns.add(column_name)
 433 |         return valid_ordering or None
