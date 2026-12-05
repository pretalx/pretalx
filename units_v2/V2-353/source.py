 542 |     @cached_property
 543 |     def object(self):
 544 |         try:
 545 |             return get_object_or_404(
 546 |                 self.get_queryset(), code__iexact=self.kwargs.get("code")
 547 |             )
 548 |         except Http404 as not_found:
 549 |             if self.request.path.rstrip("/").endswith("/new"):
 550 |                 return None
 551 |             return not_found
