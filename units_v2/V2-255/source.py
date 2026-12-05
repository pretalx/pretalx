 138 |     def render(self, value, record):
 139 |         if hasattr(value, "color"):
 140 |             color, label = value.color, str(value)
 141 |         else:
 142 |             color, label = record.color, value
 143 |         return color_dot(color=color, label=label)
