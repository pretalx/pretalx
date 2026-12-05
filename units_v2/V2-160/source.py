 366 | def filters_to_querydict(filters):
 367 |     data = QueryDict(mutable=True)
 368 |     for param, values in (filters or {}).items():
 369 |         if isinstance(values, (list, tuple)):
 370 |             data.setlist(param, [str(value) for value in values])
 371 |         else:
 372 |             data[param] = str(values)
 373 |     return data
