 233 |     def clean(self):
 234 |         data = super().clean()
 235 |         placeholders = placeholders_for_template(self.template)
 236 |         for field in ("subject", "text"):
 237 |             if value := data.get(field):
 238 |                 try:
 239 |                     validate_invitation_text(
 240 |                         value, placeholders, require_invitation_link=field == "text"
 241 |                     )
 242 |                 except forms.ValidationError as exc:
 243 |                     self.add_error(field, exc)
 244 |         return data
