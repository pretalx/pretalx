 163 |     def has_event_permission(self, permission):
 164 |         if not permission or not self.event or not self.user or not self.user.pk:
 165 |             return False
 166 |         if "." not in permission:
 167 |             model = getattr(getattr(self, "Meta", None), "model", None)
 168 |             if not model or not hasattr(model, "get_perm"):
 169 |                 return False
 170 |             permission = model.get_perm(permission)
 171 |         return self.user.has_perm(permission, self.event)
