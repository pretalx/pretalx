 100 |     @context
 101 |     @cached_property
 102 |     def invite_form(self):
 103 |         if self.action not in ("update", "detail") or not self.object:
 104 |             return None
 105 |         is_bound = (
 106 |             self.request.method == "POST" and self.request.POST.get("form") == "invite"
 107 |         )
 108 |         return TeamInviteForm(self.request.POST if is_bound else None, prefix="invite")
