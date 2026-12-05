  22 |     def get_choices(self):
  23 |         if not self.event:
  24 |             return []
  25 |         content_type_ids = (
  26 |             ActivityLog.objects.filter(event=self.event)
  27 |             .values_list("content_type", flat=True)
  28 |             .distinct()
  29 |         )
  30 |         choices = [
  31 |             FilterChoice(
  32 |                 value=str(content_type.id), label=content_type_label(content_type)
  33 |             )
  34 |             for content_type in ContentType.objects.filter(id__in=content_type_ids)
  35 |         ]
  36 |         return sorted(choices, key=lambda choice: str(choice.label))
