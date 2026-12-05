 348 |     def _increment_rate_limit(self):
 349 |         if self.ratelimit_key:
 350 |             try:
 351 |                 cache.incr(self.ratelimit_key)
 352 |             except ValueError:
 353 |                 cache.set(self.ratelimit_key, 1, LOGIN_RATE_LIMIT_WINDOW)
