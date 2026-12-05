  31 | def redirect_view(request):
  32 |     signer = signing.Signer(salt="safe-redirect")
  33 |     try:
  34 |         url = signer.unsign(request.GET.get("url", ""))
  35 |     except signing.BadSignature:
  36 |         return HttpResponseBadRequest("Invalid parameter")
  37 | 
  38 |     # We block javascript:, data: etc
  39 |     scheme = urllib.parse.urlparse(url).scheme.lower()
  40 |     if scheme and scheme not in ("http", "https", "ftp", "ftps"):
  41 |         return HttpResponseBadRequest("Invalid parameter")
  42 | 
  43 |     if not _is_samesite_referer(request):
  44 |         hostname = urllib.parse.urlparse(url).hostname or ""
  45 |         host = format_html("<strong>{}</strong>", hostname)
  46 |         return render(
  47 |             request,
  48 |             "common/redirect.html",
  49 |             {"hostname": hostname, "host": host, "url": url},
  50 |         )
  51 |     return HttpResponseRedirect(url)
