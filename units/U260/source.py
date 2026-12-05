 135 |     @action(
 136 |         detail=True, methods=["get"], permission_classes=[AllowAny], url_path="icon"
 137 |     )
 138 |     def icon(self, request, *args, **kwargs):
 139 |         """
 140 |         Returns the icon for this question as an SVG image if the question has an icon.
 141 |         """
 142 |         question = self.get_object()
 143 |         if not question.show_icon or question.icon not in PLATFORM_ICONS:
 144 |             return HttpResponse(status=404)
 145 | 
 146 |         return HttpResponse(PLATFORM_ICONS[question.icon], content_type="image/svg+xml")
