  70 | def _build_boolean(*, question, initial, help_text, **kwargs):
  71 |     widget = forms.CheckboxInput(
  72 |         attrs={"required": "required"} if question.required else {}
  73 |     )
  74 |     return forms.BooleanField(
  75 |         widget=widget,
  76 |         help_text=help_text,
  77 |         initial=((initial == "True") if initial else bool(question.default_answer)),
  78 |     )
