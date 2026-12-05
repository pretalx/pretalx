 261 |     def order_handler(self, request, *args, **kwargs):
 262 |         if not self.has_update_permission:
 263 |             return self.permission_denied()
 264 |         slug = request.GET.get("target")
 265 |         if slug not in self.list_target_slugs:
 266 |             raise Http404
 267 |         if order := request.POST.get("order"):
 268 |             ordered_positions = parse_dragsort_order(order)
 269 |             if ordered_positions is None:
 270 |                 return HttpResponseBadRequest("Invalid order parameter")
 271 |             reorder_questions(
 272 |                 request.event,
 273 |                 target=QuestionTarget.from_slug(slug),
 274 |                 ordered_positions=ordered_positions,
 275 |                 person=request.user,
 276 |             )
 277 |         return self.list(request, *args, **kwargs)
