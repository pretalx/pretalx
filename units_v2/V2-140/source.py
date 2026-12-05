 163 |     def is_valid(self):
 164 |         form_valid = super().is_valid()
 165 |         if not self._resources_enabled:
 166 |             return form_valid
 167 |         formset = self.resource_formset
 168 |         formset_valid = formset.is_valid()
 169 |         self.cfp_session["data"]["info__resources"] = {
 170 |             key: value
 171 |             for key, value in self.request.POST.items()
 172 |             if key.startswith("resource-")
 173 |         }
 174 |         try:
 175 |             self.set_formset_files(formset)
 176 |         except ValidationError:
 177 |             formset_valid = False
 178 |         if (
 179 |             formset_valid
 180 |             and self._resources_required
 181 |             and not self._formset_has_resources(formset)
 182 |         ):
 183 |             formset.non_form_errors().append(_("Please add at least one resource."))
 184 |             formset_valid = False
 185 |         return form_valid and formset_valid
