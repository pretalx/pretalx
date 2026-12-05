 756 |     def action_object_name(self):
 757 |         if self.object and self.object.user != self.request.user:
 758 |             return _("{name}'s review").format(name=self.object.user.get_display_name())
 759 |         return _("Your review")
