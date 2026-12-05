  27 | def resolve_choices(choices, value):
  28 |     if isinstance(value, (list, tuple)):
  29 |         return ", ".join(str(choices.get(item, item)) for item in value)
  30 |     return choices.get(value, value)
