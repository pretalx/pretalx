 924 |     def form_invalid(self, form):
 925 |         if is_htmx(self.request):
 926 |             field_code = self.request.POST.get("_field", "")
 927 |             return render(
 928 |                 self.request,
 929 |                 "orga/review/assignment.html#assignment-field",
 930 |                 {
 931 |                     "form_field": form[field_code],
 932 |                     "field_code": field_code,
 933 |                     "direction": self.form_type,
 934 |                 },
 935 |             )
 936 |         return super().form_invalid(form)
