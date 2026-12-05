 489 |     def get_reverse_kwargs(self, action, instance=None):
 490 |         if instance:
 491 |             return {self.lookup_field: getattr(instance, self.lookup_field)}
 492 |         return {}
