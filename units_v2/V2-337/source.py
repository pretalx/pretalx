  73 |     @cached_property
  74 |     def export_table_class(self):
  75 |         if self.object:
  76 |             return self.object.table_class
  77 |         return get_exportable_table(self.request.event, self.request.GET.get("table"))
