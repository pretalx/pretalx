 600 |     def form_valid(self, form):
 601 |         if self.request.POST.get("action") == "preview":
 602 |             return super().form_valid(form)
 603 |         sent = form.save()
 604 |         messages.success(
 605 |             self.request, _("{count} emails have been sent.").format(count=len(sent))
 606 |         )
 607 |         return redirect(self.get_success_url())
