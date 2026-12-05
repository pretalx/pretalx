 296 |     def form_valid(self, form):
 297 |         if not self.can_give_feedback:
 298 |             return super().form_invalid(form)
 299 |         result = super().form_valid(form)
 300 |         form.save()
 301 |         messages.success(self.request, phrases.agenda.feedback_success)
 302 |         return result
