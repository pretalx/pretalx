 494 |     def reverse(self, action, instance=None):
 495 |         url_name = f"{self.url_name}.{action}"
 496 |         if self.namespace:
 497 |             url_name = f"{self.namespace}:{url_name}"
 498 |         return reverse(url_name, kwargs=self.get_reverse_kwargs(action, instance))
