 361 |     @cached_property
 362 |     def base_search_url(self):
 363 |         if not self.object or self.object.target == "reviewer":
 364 |             return
 365 |         role = self.request.GET.get("role") or ""
 366 |         track = self.request.GET.get("track") or ""
 367 |         submission_type = self.request.GET.get("submission_type") or ""
 368 |         if self.object.target == "submission":
 369 |             url = self.request.event.orga_urls.submissions + "?"
 370 |             match role:
 371 |                 case "accepted":
 372 |                     url = f"{url}state=accepted&state=confirmed&"
 373 |                 case "confirmed":
 374 |                     url = f"{url}state=confirmed&"
 375 |             if track:
 376 |                 url = f"{url}track={track}&"
 377 |             if submission_type:
 378 |                 url = f"{url}submission_type={submission_type}&"
 379 |         else:
 380 |             url = self.request.event.orga_urls.speakers + "?"
 381 |         return f"{url}question_{self.object.id}="
