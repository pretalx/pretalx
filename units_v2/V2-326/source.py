 138 |     def form_valid(self, form):
 139 |         if not change_password_after_reset(
 140 |             self.kwargs.get("token"), form.cleaned_data["password"]
 141 |         ):
 142 |             return self.token_invalid()
 143 |         messages.success(self.request, phrases.cfp.auth_reset_success)
 144 |         return super().form_valid(form)
