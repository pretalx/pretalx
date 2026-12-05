  77 |     def _update_cfp_texts(self, field_name):
  78 |         field = self.fields.get(field_name)
  79 |         if not field or not self.field_configuration:
  80 |             return
  81 |         field_data = self.field_configuration.get(field_name) or {}
  82 |         field.original_help_text = field_data.get("help_text") or ""
  83 |         if field.original_help_text:
  84 |             field.help_text = rich_text(
  85 |                 str(field.original_help_text)
  86 |                 + " "
  87 |                 + str(getattr(field, "added_help_text", ""))
  88 |             )
  89 |         if field_data.get("label"):
  90 |             field.label = field_data["label"]
