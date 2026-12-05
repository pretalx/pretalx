 540 |     def is_set(self, name):
 541 |         table_filter = self.filters.get(name)
 542 |         if not table_filter:
 543 |             return False
 544 |         value = self.values[name]
 545 |         return table_filter.has_value(value) and not table_filter.is_default(value)
