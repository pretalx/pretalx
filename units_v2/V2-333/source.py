 337 |     def get(self, request, *args, **kwargs):
 338 |         if is_htmx(request) and get_htmx_target(request).startswith("table-content"):
 339 |             response = render(
 340 |                 request,
 341 |                 "common/includes/table.html#table-content",
 342 |                 {"table": self.table},
 343 |             )
 344 |             response["HX-Push-Url"] = request.get_full_path()
 345 |             return response
 346 |         return super().get(request, *args, **kwargs)
