 969 |     def post(self, request, *args, **kwargs):
 970 |         form = self.capacity_form
 971 |         if form.is_valid():
 972 |             form.save()
 973 |             messages.success(self.request, phrases.base.saved)
 974 |             return redirect(self.submission.orga_urls.signup)
 975 |         return self.get(request, *args, **kwargs)
