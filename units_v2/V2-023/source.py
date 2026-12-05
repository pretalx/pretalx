 187 |     def clean(self):
 188 |         data = super().clean()
 189 |         speaker = data.get("speaker")
 190 |         if isinstance(speaker, SpeakerProfile):
 191 |             if speaker.is_managed and data.get("send_invite"):
 192 |                 if not speaker.effective_email:
 193 |                     self.add_error(
 194 |                         "send_invite",
 195 |                         _(
 196 |                             "This speaker has no contact email address, so no invitation can be sent."
 197 |                         ),
 198 |                     )
 199 |                 else:
 200 |                     self._validate_invite_text(data)
 201 |             return data
 202 |         # speaker must be an email address
 203 |         if speaker:
 204 |             data["email"] = speaker
 205 |         if data.get("email"):
 206 |             if data.get("send_invite"):
 207 |                 self._validate_invite_text(data)
 208 |         elif data.get("name") and not data.get("confirm_email_less"):
 209 |             self.add_error(
 210 |                 "confirm_email_less",
 211 |                 _(
 212 |                     "You have not provided an email address for this speaker, so they cannot be invited or notified. Please confirm that you want to add them anyway."
 213 |                 ),
 214 |             )
 215 |         return data
