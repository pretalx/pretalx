 734 |     @transaction.atomic
 735 |     def post(self, request, *args, **kwargs):
 736 |         if not self.can_accept_invite:
 737 |             messages.error(self.request, _("You cannot accept this invitation."))
 738 |             return redirect(self.request.event.urls.user)
 739 |         accept_invitation(self.invitation, user=self.request.user)
 740 |         promote_on_invitation_match(self.request.user, self.invitation.email)
 741 |         messages.success(self.request, phrases.cfp.invite_accepted)
 742 |         return redirect("cfp:event.user.view", event=self.request.event.slug)
