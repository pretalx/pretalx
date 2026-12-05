  58 | def create_team_invite(*, team, email):
  59 |     if team.members.filter(email__iexact=email).exists():
  60 |         raise ValidationError(_("This user is already a member of the team."))
  61 |     if team.invites.filter(email__iexact=email).exists():
  62 |         raise ValidationError(_("This user has already been invited to the team."))
  63 |     invite = TeamInvite.objects.create(team=team, email=email)
  64 |     send_team_invite(invite)
  65 |     return invite
