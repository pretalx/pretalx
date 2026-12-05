 539 |     def get(self, request, *args, **kwargs):
 540 |         if is_htmx(request) and get_htmx_target(request).startswith("table-content"):
 541 |             self.object = self.get_object()
 542 |             response = render(
 543 |                 request,
 544 |                 "common/includes/table.html#table-content",
 545 |                 {"table": self.signup_table},
 546 |             )
 547 |             response["HX-Push-Url"] = request.get_full_path()
 548 |             return response
 549 |         return super().get(request, *args, **kwargs)
