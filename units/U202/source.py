 427 |     def set_data(self, data):
 428 |         super().set_data(data)
 429 |         # The ProfilePictureWidget stores the chosen action (upload, select_N,
 430 |         # remove, keep) in a hidden input ``avatar_action`` that lives outside
 431 |         # cleaned_data.  Persist it so the widget can reconstruct the correct
 432 |         # state when the form is later rebuilt from session storage.
 433 |         if hasattr(self, "request") and self.request.method == "POST":
 434 |             avatar_action = self.request.POST.get("avatar_action")
 435 |             if avatar_action and avatar_action != "keep":
 436 |                 self.cfp_session["data"][self.identifier]["avatar_action"] = (
 437 |                     avatar_action
 438 |                 )
