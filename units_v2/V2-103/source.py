 201 |     def get_context_data(self, **kwargs):
 202 |         result = super().get_context_data(**kwargs)
 203 |         formset = self.resource_formset
 204 |         if formset:
 205 |             stored_files = self._get_stored_resource_files()
 206 |             for form in formset.forms:
 207 |                 file_key = f"{form.prefix}-resource"
 208 |                 stored = stored_files.get(file_key)
 209 |                 form.fields["resource"].widget.stored_filename = (
 210 |                     stored.name if stored else None
 211 |                 )
 212 |         result["resource_formset"] = formset
 213 |         result["resources_enabled"] = self._resources_enabled
 214 |         if self._resources_enabled:
 215 |             result["force_multipart"] = True
 216 |         return result
