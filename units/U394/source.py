 392 |     def filter(self, qs, value):
 393 |         active = Resource.objects.filter(
 394 |             active_resource_filter(), submission=OuterRef("pk")
 395 |         )
 396 |         return qs.filter(Exists(active) if value else ~Exists(active))
