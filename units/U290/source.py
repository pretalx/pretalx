 289 |     def post(self, request, *args, **kwargs):
 290 |         warnings = []
 291 |         try:
 292 |             with transaction.atomic():
 293 |                 remove_team_member(
 294 |                     team=self.team, member=self.member, actor=self.request.user
 295 |                 )
 296 |                 warnings = check_access_permissions(self.request.organiser)
 297 |                 messages.success(request, _("The member was removed from the team."))
 298 |         except (ValidationError, IntegrityError) as e:
 299 |             messages.error(request, str(e))
 300 |             return redirect(self.action_back_url)
 301 | 
 302 |         for __, message in warnings:
 303 |             messages.warning(request, message)
 304 |         return redirect(self.action_back_url)
