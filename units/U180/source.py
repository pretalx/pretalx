 268 |     @extend_schema_field(list[int])
 269 |     def get_tags(self, obj):
 270 |         public_tags = self.context.get("public_tags", True)
 271 |         # Use prefetched tags, filter in Python to avoid busting prefetch cache
 272 |         tags = list(obj.tags.all())
 273 |         if public_tags:
 274 |             tags = [tag for tag in tags if tag.is_public]
 275 |         if serializer := self.get_extra_flex_field("tags"):
 276 |             return serializer.to_representation(tags)
 277 |         return [tag.pk for tag in tags]
