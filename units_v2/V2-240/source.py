 352 |     def has_changed(self, initial, data):
 353 |         if not isinstance(data, dict):
 354 |             return False
 355 |         return data.get("action", "keep") != "keep"
