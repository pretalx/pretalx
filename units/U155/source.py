 311 |     def _grouped_choices(self):
 312 |         grouped = []
 313 |         for choice in self.choices:
 314 |             group = str(choice.group or "")
 315 |             if group and grouped and grouped[-1][0] == group:
 316 |                 grouped[-1][1].append((choice.value, choice.label))
 317 |             elif group:
 318 |                 grouped.append((group, [(choice.value, choice.label)]))
 319 |             else:
 320 |                 grouped.append((choice.value, choice.label))
 321 |         return grouped
