  17 | def _is_samesite_referer(request):
  18 |     referer = request.headers.get("referer")
  19 |     if referer is None:
  20 |         return False
  21 | 
  22 |     referer = urllib.parse.urlparse(referer)
  23 | 
  24 |     # Make sure we have a valid URL for Referer.
  25 |     if "" in (referer.scheme, referer.netloc):
  26 |         return False
  27 | 
  28 |     return (referer.scheme, referer.netloc) == (request.scheme, request.get_host())
