  81 |     def form_valid(self, form):
  82 |         if not form.has_speaker_data:
  83 |             return redirect(self.request.event.orga_urls.speakers)
  84 |         try:
  85 |             with transaction.atomic():
  86 |                 speaker = form.create_speaker(user=self.request.user)
  87 |         except SendMailException as exception:
  88 |             form.add_error(None, str(exception))
  89 |             return self.form_invalid(form)
  90 |         messages.success(self.request, _("The speaker has been created."))
  91 |         return redirect(speaker.orga_urls.base)
