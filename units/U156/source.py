 506 |     @cached_property
 507 |     def values(self):
 508 |         if self.apply_initials and not self._has_any_param():
 509 |             self._apply_initials()
 510 |         values = {}
 511 |         for name, table_filter in self.filters.items():
 512 |             data = self.data
 513 |             # We check availability lazy on demand, otherwise we would
 514 |             # eval filter choices unnecessarily, which can include expensive
 515 |             # query counts.
 516 |             if (
 517 |                 any(param in data for param in table_filter.get_params())
 518 |                 and not table_filter.is_available()
 519 |             ):
 520 |                 data = QueryDict()
 521 |             values[name] = table_filter.value = table_filter.parse(data)
 522 |         return values
