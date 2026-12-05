  17 |     def get(self, request, *args, **kwargs):
  18 |         url = get_next_url(request, omit_params=["locale"]) or "/"
  19 |         resp = HttpResponseRedirect(url)
  20 |         locale = request.GET.get("locale")
  21 |         if locale in (lc for lc, __ in settings.LANGUAGES):
  22 |             if request.user.is_authenticated:
  23 |                 request.user.locale = locale
  24 |                 request.user.save()
  25 |                 event = getattr(request, "event", None)
  26 |                 if event and (profile := request.user.get_speaker(event, create=False)):
  27 |                     profile.locale = locale
  28 |                     profile.save(update_fields=["locale"])
  29 | 
  30 |             max_age = dt.timedelta(seconds=10 * 365 * 24 * 60 * 60)
  31 |             if hasattr(dt, "UTC"):
  32 |                 expires = dt.datetime.now(dt.UTC) + max_age
  33 |             else:
  34 |                 expires = dt.datetime.utcnow() + max_age  # noqa: DTZ003  -- fallback for Python 3.10
  35 |             resp.set_cookie(
  36 |                 settings.LANGUAGE_COOKIE_NAME,
  37 |                 locale,
  38 |                 max_age=max_age,
  39 |                 expires=expires.strftime("%a, %d-%b-%Y %H:%M:%S GMT"),
  40 |                 domain=settings.SESSION_COOKIE_DOMAIN,
  41 |             )
  42 |         return resp
