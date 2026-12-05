  33 | def form_field_choices(field):
  34 |     if not isinstance(field, forms.ChoiceField) or isinstance(
  35 |         field, forms.ModelChoiceField
  36 |     ):
  37 |         return {}
  38 |     return dict(field.choices)
