  29 |     def process_response(self, request, response):
  30 |         try:
  31 |             accessed = request.session.accessed
  32 |             modified = request.session.modified
  33 |             empty = request.session.is_empty()
  34 |         except AttributeError:
  35 |             pass
  36 |         else:
  37 |             # First check if we need to delete this cookie.
  38 |             # The session should be deleted only if the session is entirely empty
  39 |             if settings.SESSION_COOKIE_NAME in request.COOKIES and empty:
  40 |                 response.delete_cookie(settings.SESSION_COOKIE_NAME)
  41 |                 return response
  42 |             if accessed:
  43 |                 patch_vary_headers(response, ("Cookie",))
  44 |             if modified or settings.SESSION_SAVE_EVERY_REQUEST:
  45 |                 max_age = None
  46 |                 expires = None
  47 |                 if not request.session.get_expire_at_browser_close():
  48 |                     max_age = request.session.get_expiry_age()
  49 |                     expires_time = time.time() + max_age
  50 |                     expires = http_date(expires_time)
  51 |                 # Save the session data and refresh the client cookie.
  52 |                 # Skip session save for 500 responses, refs #3881.
  53 |                 if response.status_code != 500:
  54 |                     try:
  55 |                         request.session.save()
  56 |                     except UpdateError:
  57 |                         request.session.create()
  58 |                     response.set_cookie(
  59 |                         settings.SESSION_COOKIE_NAME,
  60 |                         request.session.session_key,
  61 |                         max_age=max_age,
  62 |                         expires=expires,
  63 |                         domain=get_cookie_domain(request),
  64 |                         path=settings.SESSION_COOKIE_PATH,
  65 |                         secure=request.scheme == "https",
  66 |                         httponly=settings.SESSION_COOKIE_HTTPONLY or None,
  67 |                         samesite=settings.SESSION_COOKIE_SAMESITE,
  68 |                     )
  69 |         return response
