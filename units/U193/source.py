  41 | def get_client_ip(request):
  42 |     # Currently, client IP is only used for rate-limiting login and registration.
  43 |     # Reverse proxies tend to either replace or *append* the address they saw,
  44 |     # which makes the right side of the X-Forwarded-For header trusted, while
  45 |     # the left side may be spoofed in append-only proxies.
  46 |     # As there may be multiple trusted proxies in a row, e.g. due to load balancers,
  47 |     # we offer the TRUSTED_PROXY_COUNT setting to tell which address (counted from
  48 |     # the right) should be used.
  49 |     count = settings.TRUSTED_PROXY_COUNT
  50 |     if count > 0:
  51 |         x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
  52 |         if x_forwarded_for:
  53 |             entries = [
  54 |                 entry.strip() for entry in x_forwarded_for.split(",") if entry.strip()
  55 |             ]
  56 |             if len(entries) >= count:
  57 |                 return entries[-count]
  58 |     return request.META.get("REMOTE_ADDR")
