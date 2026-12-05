 202 |     @transaction.atomic
 203 |     def save(self):
 204 |         super().save()
 205 |         if "contact_email" in self.changed_data:
 206 |             old_email = self.speaker.email
 207 |             self.speaker.email = self.cleaned_data.get("contact_email") or None
 208 |             self.speaker.save(update_fields=["email"])
 209 |             apply_speaker_profile_changes(self.speaker, ["email"], old_email=old_email)
