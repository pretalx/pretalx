  58 |     def get_queryset(self):
  59 |         event = self.request.event
  60 |         usable = {
  61 |             table_class.__name__
  62 |             for table_class in usable_export_tables(event, self.request.user)
  63 |         }
  64 |         return event.table_exports.filter(table__in=usable)
