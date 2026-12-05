  10 | def update_token_events(token):
  11 |     """Drop events the token's user can no longer reach; expire the token if
  12 |     nothing remains. Called when a user loses team access.
  13 |     """
  14 |     if token.user.is_administrator:
  15 |         # Administrators can reach every event, so their tokens do not need
  16 |         # to be shrunk or expired.
  17 |         return
  18 |     if token.all_events:
  19 |         # We only need to update all_events tokens if the user has lost
  20 |         # all permissions to related events, so they do not re-activate
  21 |         # unexpectedly.
  22 |         if not token.user.get_events_with_any_permission():
  23 |             token.expires = now()
  24 |             token.save(update_fields=["expires"])
  25 |         return
  26 |     permitted = set(token.user.get_events_with_any_permission())
  27 |     to_remove = set(token.limit_events.all()) - permitted
  28 |     if not to_remove:
  29 |         return
  30 |     token.limit_events.remove(*to_remove)
  31 |     if not token.limit_events.exists():
  32 |         token.expires = now()
  33 |         token.save(update_fields=["expires"])
