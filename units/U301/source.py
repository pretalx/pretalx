 200 |     def save(self):
 201 |         if (
 202 |             not getattr(self, "cleaned_data", None)
 203 |             or "availabilities" not in self.fields
 204 |         ):
 205 |             return None
 206 |         self.fields["availabilities"].save(
 207 |             self.speaker, self.cleaned_data.get("availabilities")
 208 |         )
 209 |         return self.speaker
