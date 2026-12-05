  12 | @transaction.atomic
  13 | def create_organiser_with_team(*, name, slug, users=None):
  14 |     organiser = Organiser(name=name, slug=slug)
  15 |     organiser.full_clean()
  16 |     organiser.save()
  17 |     team = Team.objects.create(
  18 |         organiser=organiser,
  19 |         name=f"Team {name}",
  20 |         can_create_events=True,
  21 |         can_change_teams=True,
  22 |         can_change_organiser_settings=True,
  23 |     )
  24 |     for user in users:
  25 |         team.members.add(user)
  26 |     return organiser, team
