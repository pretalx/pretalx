  25 | def url_info(request):
  26 |     if (
  27 |         request.resolver_match
  28 |         and set(request.resolver_match.namespaces) & {"orga", "plugins"}
  29 |         and not request.user.is_anonymous
  30 |     ):
  31 |         try:
  32 |             url_name = resolve(request.path_info).url_name
  33 |         except Http404:
  34 |             url_name = ""
  35 |         return {"url_name": url_name}
  36 |     return {}
