 662 |     def get_queryset(self):
 663 |         # We use the table base queryset where possible
 664 |         base_queryset = getattr(self.table_class, "base_queryset", None)
 665 |         if (
 666 |             base_queryset
 667 |             and base_queryset.__func__ is not PretalxTable.base_queryset.__func__
 668 |         ):
 669 |             return base_queryset(self.request.event, self.request.user)
 670 |         return super().get_queryset()
