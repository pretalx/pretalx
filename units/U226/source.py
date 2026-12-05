  11 |     def get_ordering(self, request, queryset, view):
  12 |         ordering = list(super().get_ordering(request, queryset, view) or ())
  13 |         opts = queryset.model._meta
  14 |         if not {"pk", opts.pk.name, opts.pk.attname} & {
  15 |             field.lstrip("-") for field in ordering
  16 |         }:
  17 |             ordering.append("pk")
  18 |         return ordering
