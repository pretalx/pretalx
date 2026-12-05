  22 | def get_language_from_query(request, supported):
  23 |     lang = request.GET.get("lang")
  24 |     if lang:
  25 |         lang = lang.lower()
  26 |         if lang not in supported:
  27 |             prefix = lang.split("-")[0]
  28 |             lang = validate_language(lang, supported) or next(
  29 |                 (
  30 |                     code
  31 |                     for code in supported
  32 |                     if code == prefix or code.startswith(f"{prefix}-")
  33 |                 ),
  34 |                 None,
  35 |             )
  36 |         if lang:
  37 |             request.COOKIES[settings.LANGUAGE_COOKIE_NAME] = lang
  38 |             return lang
