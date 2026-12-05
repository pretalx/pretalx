  86 | def remap_filters(filters, **maps):
  87 |     result = {}
  88 |     for param, values in filters.items():
  89 |         new_param, new_values = _remap_filter(param, values, **maps)
  90 |         if new_param and new_values:
  91 |             result[new_param] = new_values
  92 |     return result
