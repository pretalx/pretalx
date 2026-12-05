 185 |     def clean(self):
 186 |         data = super().clean()
 187 |         changes_login_data = "email" in self.changed_data or data.get("password")
 188 |         if (
 189 |             changes_login_data
 190 |             and not data.get("old_password")
 191 |             and "old_password" not in self.errors
 192 |         ):
 193 |             self.add_error(
 194 |                 "old_password",
 195 |                 forms.ValidationError(
 196 |                     _("Please enter your current password to change your login data."),
 197 |                     code="pw_current_required",
 198 |                 ),
 199 |             )
 200 |         return data
