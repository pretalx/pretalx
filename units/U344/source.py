 519 |     @cached_property
 520 |     def permission_object(self):
 521 |         if self.is_generic:
 522 |             return self.get_generic_permission_object()
 523 |         return self.get_permission_object()
