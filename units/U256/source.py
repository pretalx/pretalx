 193 | def _build_datetime(*, question, initial, help_text, **kwargs):
 194 |     attrs = {}
 195 |     if question.min_datetime:
 196 |         attrs["min"] = question.min_datetime.isoformat()
 197 |     if question.max_datetime:
 198 |         attrs["max"] = question.max_datetime.isoformat()
 199 |     field = DateTimeField(
 200 |         widget=HtmlDateTimeInput(attrs=attrs),
 201 |         help_text=help_text,
 202 |         initial=(
 203 |             dt.datetime.fromisoformat(initial).astimezone(question.event.tz)
 204 |             if initial
 205 |             else None
 206 |         ),
 207 |     )
 208 |     _attach_validator(field, question.min_datetime, MinDateTimeValidator)
 209 |     _attach_validator(field, question.max_datetime, MaxDateTimeValidator)
 210 |     return field
