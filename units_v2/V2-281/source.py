  35 | def get_htmx_current_url(request):
  36 |     url = request.headers.get("HX-Current-URL")
  37 |     if not url or not url_has_allowed_host_and_scheme(
  38 |         url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
  39 |     ):
  40 |         return None
  41 |     parsed = urlparse(url)
  42 |     return f"{parsed.path}?{parsed.query}" if parsed.query else parsed.path
