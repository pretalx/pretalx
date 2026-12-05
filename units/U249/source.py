 329 |     def form_valid(self, form):
 330 |         form.instance.event = self.request.event
 331 |         result = super().form_valid(form)
 332 |         action = form.data.get("form", "save")
 333 |         if action == "send":
 334 |             errors = get_send_mail_exceptions(self.request)
 335 |             if errors:
 336 |                 for error in errors:
 337 |                     messages.error(self.request, error)
 338 |                 return redirect(self.get_success_url())
 339 |             send_draft(form.instance)
 340 |             messages.success(self.request, _("The email has been sent."))
 341 |         else:  # action == 'save'
 342 |             messages.success(
 343 |                 self.request,
 344 |                 _(
 345 |                     "The email has been saved. When you send it, the updated text will be used."
 346 |                 ),
 347 |             )
 348 |         return result
