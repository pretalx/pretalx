 554 |     def post(self, *args, **kwargs):
 555 |         if not self.request.user.is_anonymous:
 556 |             accept_team_invite(self.invitation, user=self.request.user)
 557 |             promote_on_invitation_match(self.request.user, self.invitation.email)
 558 |             messages.info(self.request, _("You are now part of the team!"))
 559 |             return redirect(reverse("orga:event.list"))
 560 |         return super().post(*args, **kwargs)
