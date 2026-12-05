  79 |     def dispatch(self, request, *args, **kwargs):
  80 |         if version := request.GET.get("version"):
  81 |             kwargs["version"] = version
  82 |             try:
  83 |                 target = reverse(
  84 |                     f"agenda:versioned-{request.resolver_match.url_name}",
  85 |                     args=args,
  86 |                     kwargs=kwargs,
  87 |                 )
  88 |             except NoReverseMatch:
  89 |                 raise Http404 from None
  90 |             return HttpResponsePermanentRedirect(target)
  91 |         return super().dispatch(request, *args, **kwargs)
