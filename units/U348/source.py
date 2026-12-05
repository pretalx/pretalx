  82 |     @context
  83 |     @cached_property
  84 |     def filterset(self):
  85 |         context = self.get_filter_context()
  86 |         filters = self.get_view_filters(context)
  87 |         if not filters:
  88 |             return None
  89 |         return TableFilterSet(
  90 |             filters,
  91 |             data=self.request.GET,
  92 |             context=context,
  93 |             form_id=f"filter-form-{self.filter_table_name}",
  94 |         )
