 198 |     def save(self, commit=True, **kwargs):
 199 |         for key, value in self.default_values.items():
 200 |             setattr(self.instance, key, value)
 201 |         result = super().save(commit=commit, **kwargs)
 202 |         # Image processing requires a saved row; with commit=False the
 203 |         # caller is responsible for it after persisting the instance.
 204 |         if commit and "image" in self.cleaned_data:
 205 |             self.instance.process_image("image")
 206 |         return result
