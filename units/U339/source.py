 601 |     @cached_property
 602 |     def filtered_count(self):
 603 |         if self._filtered_qs is None:
 604 |             return 0
 605 |         return self._filtered_qs.count()
