 167 |     def clean_speaker(self):
 168 |         value = (self.cleaned_data.get("speaker") or "").strip()
 169 |         if not value:
 170 |             return None
 171 |         if value.startswith("profile:"):
 172 |             if self.standalone:
 173 |                 raise forms.ValidationError(_("This speaker already exists."))
 174 |             code = value.removeprefix("profile:")
 175 |             profile = (
 176 |                 SpeakerProfile.objects.filter(event=self.event, code__iexact=code)
 177 |                 .select_related("user", "event__cfp")
 178 |                 .first()
 179 |             )
 180 |             if not profile:
 181 |                 raise forms.ValidationError(
 182 |                     _("This speaker profile does not exist (anymore).")
 183 |                 )
 184 |             return profile
 185 |         return forms.EmailField().clean(value)
