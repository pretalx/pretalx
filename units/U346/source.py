 688 |     def _clamp_page_size(self, size):
 689 |         if max_page_size := getattr(
 690 |             self, "max_page_size", settings.MAX_PAGINATION_LIMIT
 691 |         ):
 692 |             return min(max_page_size, size)
 693 |         return size
