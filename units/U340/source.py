   9 | @register.filter(is_safe=True)
  10 | def title_segment(value):
  11 |     """Strip a page title segment and add the separator."""
  12 |     value = value.strip().removesuffix("::").strip()
  13 |     return f"{value} :: " if value else ""
