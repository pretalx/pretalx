 192 |     def clean_tags(self):
 193 |         tags = set(self.cleaned_data.get("tags") or ())
 194 |         if not self.instance._state.adding:
 195 |             tags |= set(self.instance.tags.filter(is_public=False))
 196 |         return tags
