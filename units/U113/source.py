 279 |     @extend_schema_field(list[int])
 280 |     def get_resources(self, obj):
 281 |         public_resources = self.context.get("public_resources", True)
 282 |         # Use prefetched resources, filter in Python to avoid busting prefetch cache
 283 |         resources = [r for r in obj.resources.all() if r.url]
 284 |         if public_resources:
 285 |             resources = [r for r in resources if r.is_public]
 286 |         resources.sort(key=lambda r: r.link or "")
 287 |         if serializer := self.get_extra_flex_field("resources"):
 288 |             return serializer.to_representation(resources)
 289 |         return [r.pk for r in resources]
