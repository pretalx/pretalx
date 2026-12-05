 269 |     def _select_locale(self, request):
 270 |         supported = (
 271 |             request.event.locales
 272 |             if request.event
 273 |             else list(settings.LANGUAGES_INFORMATION)
 274 |         )
 275 |         language = (
 276 |             get_language_from_query(request, supported)
 277 |             or get_language_from_user(request, supported)
 278 |             or get_language_from_cookie(request, supported)
 279 |             or get_language_from_browser(request, supported)
 280 |             or get_language_from_event(request, supported)
 281 |             or settings.LANGUAGE_CODE
 282 |         )
 283 |         translation.activate(language)
 284 |         request.LANGUAGE_CODE = translation.get_language()
 285 | 
 286 |         with suppress(zoneinfo.ZoneInfoNotFoundError):
 287 |             if request.event:
 288 |                 tzname = request.event.timezone
 289 |             elif request.user.is_authenticated:
 290 |                 tzname = request.user.timezone
 291 |             else:
 292 |                 tzname = settings.TIME_ZONE
 293 |             timezone.activate(zoneinfo.ZoneInfo(tzname))
 294 |             request.timezone = tzname
