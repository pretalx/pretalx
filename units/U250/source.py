 888 |     def form_valid(self, form):
 889 |         if self.object.is_anonymised:
 890 |             message = _("The anonymisation has been updated.")
 891 |         else:
 892 |             message = _("This proposal is now marked as anonymised.")
 893 |         form.save()
 894 |         messages.success(self.request, message)
 895 |         if self.request.POST.get("action", "save") == "next" and self.next_unanonymised:
 896 |             return redirect(self.next_unanonymised.orga_urls.anonymise)
 897 |         return redirect(self.object.orga_urls.anonymise)
