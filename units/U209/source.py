 503 |     def _is_model_field(self, field_name):
 504 |         """Check if field_name is a valid model field that can be used for ordering."""
 505 |         if not hasattr(self, "Meta") or not hasattr(self.Meta, "model"):
 506 |             return False
 507 |         try:
 508 |             self.Meta.model._meta.get_field(field_name)
 509 |         except FieldDoesNotExist:
 510 |             return False
 511 |         else:
 512 |             return True
