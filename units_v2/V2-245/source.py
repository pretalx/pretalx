 547 |     def format_value(self, value):
 548 |         if value and isinstance(value, dt.datetime):
 549 |             return value.strftime("%Y-%m-%dT%H:%M")
 550 |         return value
