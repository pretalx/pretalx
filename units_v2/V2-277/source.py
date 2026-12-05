 500 |     def get_generic_title(self, instance=None):
 501 |         if instance:
 502 |             return str(instance)
 503 |         return self.model._meta.object_name
