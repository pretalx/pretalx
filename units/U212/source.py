  54 | def user_teams_in_organiser(user, organiser, **filters):
  55 |     """The user's teams within ``organiser``, optionally narrowed by extra
  56 |     field filters (e.g. ``can_change_teams=True``).
  57 | 
  58 |     Used by predicates that need to look up team-granted permissions on an
  59 |     organiser without an event in scope, where the cached
  60 |     ``get_permissions_for_event`` does not apply.
  61 |     """
  62 |     return [
  63 |         team
  64 |         for team in user.cached_teams
  65 |         if team.organiser_id == organiser.pk
  66 |         and all(getattr(team, field) == value for field, value in filters.items())
  67 |     ]
