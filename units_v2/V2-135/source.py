  54 | def get_api_version_from_request(request):
  55 |     api_version = (
  56 |         request.headers.get("pretalx-version")
  57 |         or getattr(request.auth, "version", None)
  58 |         or CURRENT_VERSION
  59 |     )
  60 |     if message := get_unsupported_version_message(api_version):
  61 |         raise exceptions.APIException(message)
  62 | 
  63 |     if request.auth and not request.auth.version:
  64 |         request.auth.version = api_version
  65 |         request.auth.save(update_fields=["version"])
  66 | 
  67 |     return api_version
