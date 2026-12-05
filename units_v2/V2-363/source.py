 151 |     def __init__(self, *args, speaker, **kwargs):
 152 |         self.speaker = speaker
 153 |         kwargs.setdefault("initial", {}).setdefault("contact_email", speaker.email)
 154 |         super().__init__(*args, user=speaker.user, **kwargs)
 155 |         self.email_change_context = {"event": speaker.event, "orga": False}
 156 |         if not self.fields["email"].disabled:
 157 |             self.fields["email"].help_text = _(
 158 |                 "Used to log in and for password resets. Emails from this event "
 159 |                 "go to the contact email below when you set one."
 160 |             )
 161 |         self.fields["old_password"].required = False
 162 |         self.fields["old_password"].help_text = _(
 163 |             "Your old password is only required if you change your account email address or password."
 164 |         )
 165 |         contact_field = self.fields["contact_email"]
 166 |         contact_field.widget.attrs.setdefault("placeholder", self.user.email)
 167 |         contact_field.help_text = format_lazy(
 168 |             "{} {}",
 169 |             _("All emails this event sends to you go to this address."),
 170 |             _("Leave empty to use the account email address ({email}).").format(
 171 |                 email=self.user.email
 172 |             ),
 173 |         )
