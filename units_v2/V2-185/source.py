 158 |     @transaction.atomic
 159 |     def save(self, **kwargs):
 160 |         self.instance.name = self.cleaned_data["name"]
 161 |         super().save(**kwargs)
 162 |         if "avatar" in self.fields:
 163 |             self.fields["avatar"].save(
 164 |                 self.instance, self.user, self.cleaned_data.get("avatar")
 165 |             )
 166 |         if "availabilities" in self.fields:
 167 |             self.fields["availabilities"].save(
 168 |                 self.instance, self.cleaned_data.get("availabilities")
 169 |             )
 170 |         apply_speaker_profile_changes(
 171 |             self.instance, self.changed_data, old_email=self.initial.get("email")
 172 |         )
 173 |         return self.instance
