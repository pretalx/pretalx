  44 |     def __init__(self, *args, **kwargs):
  45 |         super().__init__(*args, **kwargs)
  46 | 
  47 |         # Placing reviewer emails in the outbox would lead to a **ton** of permission
  48 |         # issues: who is allowed to see them, who to edit/send them, etc.
  49 |         self.fields.pop("skip_queue")
  50 | 
  51 |         reviewer_teams = event_reviewer_teams(self.event)
  52 |         other_teams = self.event.teams.exclude(is_reviewer=True)
  53 |         if reviewer_teams and other_teams:
  54 |             self.fields["recipients"].choices = [
  55 |                 (_("Reviewers"), [(team.pk, team.name) for team in reviewer_teams]),
  56 |                 (_("Other teams"), [(team.pk, team.name) for team in other_teams]),
  57 |             ]
  58 |         else:
  59 |             self.fields["recipients"].choices = [
  60 |                 (team.pk, team.name) for team in self.event.teams.all()
  61 |             ]
