 455 |     def get_success_url(self):
 456 |         if self.next_url:
 457 |             return self.next_url
 458 |         if self.action == "delete" or self.detail_is_update:
 459 |             return self.reverse("list")
 460 |         return self.reverse("detail", instance=self.object)
