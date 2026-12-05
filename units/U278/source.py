 434 |     @property
 435 |     def action_back_url(self):
 436 |         if url := get_next_url(self.request):
 437 |             return url
 438 |         if back := self.request.GET.get("back"):
 439 |             return back
 440 |         # Fallback if we don't have a next parameter: go up one level
 441 |         return self.request.path.rsplit("/", 2)[0]
