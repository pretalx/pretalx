 150 |     def form_handler(self, request, *args, **kwargs):
 151 |         if self.action == "update" and request.POST.get("form") == "invite":
 152 |             return self.invite_form_handler(request)
 153 |         return super().form_handler(request, *args, **kwargs)
