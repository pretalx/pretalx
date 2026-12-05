 157 |     @transaction.atomic
 158 |     def form_valid(self, form):
 159 |         if not self.sform.is_valid():  # pragma: no cover -- sform has only optional boolean fields, cannot be made invalid through POST
 160 |             messages.error(self.request, phrases.base.error_saving_changes)
 161 |             return self.form_invalid(form)
 162 |         messages.success(self.request, phrases.base.saved)
 163 |         with (
 164 |             log_settings_changes(
 165 |                 self.object,
 166 |                 "pretalx.cfp.update",
 167 |                 person=self.request.user,
 168 |                 forms=(form,),
 169 |             ),
 170 |             log_settings_changes(
 171 |                 self.request.event,
 172 |                 "pretalx.event.update",
 173 |                 person=self.request.user,
 174 |                 forms=(self.sform,),
 175 |             ),
 176 |         ):
 177 |             result = super().form_valid(form)
 178 |             self.sform.save()
 179 |         return result
