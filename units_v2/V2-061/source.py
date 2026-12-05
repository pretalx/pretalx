 173 |     @context
 174 |     @cached_property
 175 |     def permission_action(self):
 176 |         kwargs = getattr(self, "kwargs", None)
 177 |         if kwargs and not any(_id in self.kwargs for _id in ("pk", "code")):
 178 |             if permission := self.create_permission_required:
 179 |                 # If there is a create_permission and we don't have it, raise
 180 |                 if not self._check_permission(permission):
 181 |                     raise Http404
 182 |                 return "create"
 183 |             if self._check_permission(self.write_permission_required):
 184 |                 # If there is no create permission, we're probably not in an object view
 185 |                 return "create"
 186 |             return "view"
 187 |         if self._check_permission(self.write_permission_required):
 188 |             return "edit"
 189 |         return "view"
