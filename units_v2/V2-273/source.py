 390 |     @transaction.atomic
 391 |     def form_handler(self, request, *args, **kwargs):
 392 |         """POST handler for create and update views."""
 393 |         form = self.get_form(
 394 |             instance=self.object, data=request.POST, files=request.FILES
 395 |         )
 396 |         if form.is_valid():
 397 |             return self.form_valid(form)
 398 |         return self.form_invalid(form)
