 172 |     def perform_delete(self):
 173 |         warnings = []
 174 |         with transaction.atomic():
 175 |             self.object.log_action(
 176 |                 "pretalx.team.delete", person=self.request.user, orga=True
 177 |             )
 178 |             self.object.invites.all().delete()
 179 |             self.object.delete()
 180 |             warnings = check_access_permissions(self.request.organiser)
 181 |             messages.success(self.request, _("The team was removed."))
 182 | 
 183 |         for __, message in warnings:
 184 |             messages.warning(self.request, message)
 185 |         return True
