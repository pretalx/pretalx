 525 |     def format_value(self, value):
 526 |         if value and isinstance(value, (dt.date, dt.datetime)):
 527 |             return value.strftime("%Y-%m-%d")
 528 |         return value
