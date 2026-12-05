  68 | @transaction.atomic
  69 | def accept_team_invite(invite, *, user):
  70 |     # Lock so that an invite can only be used once
  71 |     invite = (
  72 |         TeamInvite.objects.select_for_update(of=("self",))
  73 |         .with_team()
  74 |         .filter(pk=invite.pk)
  75 |         .first()
  76 |     )
  77 |     if invite is None:
  78 |         return
  79 |     team = invite.team
  80 |     team.members.add(user)
  81 |     team.save()
  82 |     team.organiser.log_action("pretalx.invite.orga.accept", person=user, orga=True)
  83 |     invite.delete()
