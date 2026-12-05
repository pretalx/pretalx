 145 |     def value(self, value):
 146 |         if hasattr(value, "color"):
 147 |             return str(value)
 148 |         return value
