 360 |     def optgroups(self, name, value, attrs=None):
 361 |         groups = []
 362 |         has_selected = False
 363 |         current_group = object()
 364 |         subgroup = None
 365 |         group_index = -1
 366 |         for choice_value, option_label in self.choices:
 367 |             option_value = "" if choice_value is None else choice_value
 368 |             instance = getattr(option_value, "instance", None)
 369 |             group = self.group_by(instance) if instance is not None else None
 370 |             if group != current_group:
 371 |                 current_group = group
 372 |                 subgroup = []
 373 |                 group_index += 1
 374 |                 group_name = group[0] if group is not None else None
 375 |                 groups.append((group_name, subgroup, group_index))
 376 |             selected = (not has_selected or self.allow_multiple_selected) and str(
 377 |                 option_value
 378 |             ) in value
 379 |             has_selected |= selected
 380 |             subgroup.append(
 381 |                 self.create_option(
 382 |                     name,
 383 |                     option_value,
 384 |                     option_label,
 385 |                     selected,
 386 |                     group_index,
 387 |                     subindex=len(subgroup),
 388 |                     attrs=attrs,
 389 |                 )
 390 |             )
 391 |         return groups
