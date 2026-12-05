  96 | def settings_keys(*forms):
  97 |     keys = []
  98 |     for form in forms:
  99 |         keys += [
 100 |             f"{path}.{name}"
 101 |             for name, path in getattr(form.Meta, "json_fields", {}).items()
 102 |         ]
 103 |         keys += [
 104 |             f"settings.{name}" for name in getattr(form.Meta, "hierarkey_fields", ())
 105 |         ]
 106 |     return keys
