  87 |     def apply_function_ordering(self, queryset, descending):
  88 |         """Apply function-based annotations and return (queryset, order_keys).
  89 | 
  90 |         This method is used by both:
  91 |         - order() for django_tables2's single-column ordering
  92 |         - PretalxTable._apply_ordering() for multi-column sorting
  93 | 
  94 |         Returns a tuple of (annotated_queryset, list_of_order_keys).
  95 |         """
  96 |         order_keys = []
  97 |         for plain_field, func in self.order_function_lookup.items():
  98 |             annotation_key = f"_sort_{plain_field.replace('__', '_')}"
  99 |             queryset = queryset.annotate(**{annotation_key: func})
 100 |             if descending:
 101 |                 annotation_key = f"-{annotation_key}"
 102 |             order_keys.append(annotation_key)
 103 |         return queryset, order_keys
