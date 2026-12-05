  41 | def get_language_from_user(request, supported):
  42 |     if request.user.is_authenticated:
  43 |         return validate_language(request.user.locale, supported)
