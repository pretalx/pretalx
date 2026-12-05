 395 |     def selected_values(self, value):
 396 |         if value is None:
 397 |             return [EMPTY_VALUE]
 398 |         return ["true" if value else "false"]
