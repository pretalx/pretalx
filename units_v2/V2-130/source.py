  26 |     def authenticate_credentials(self, key):
  27 |         model = self.get_model()
  28 |         try:
  29 |             token = (
  30 |                 model.objects.active()
  31 |                 .select_related("user")
  32 |                 .prefetch_related("limit_events")
  33 |                 .get(token=key)
  34 |             )
  35 |         except model.DoesNotExist:
  36 |             raise exceptions.AuthenticationFailed("Invalid token.") from None
  37 |         if not is_any_organiser(token.user, None):
  38 |             raise exceptions.AuthenticationFailed("Invalid token.")
  39 | 
  40 |         timestamp = now()
  41 |         last_used_interval = dt.timedelta(minutes=1)
  42 |         if not token.last_used or token.last_used < timestamp - last_used_interval:
  43 |             token.last_used = timestamp
  44 |             token.save(update_fields=["last_used"])
  45 | 
  46 |         return token.user, token
