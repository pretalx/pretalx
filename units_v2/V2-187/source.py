 110 |     def has_endpoint_permission(self, endpoint, method):
 111 |         if method == "partial_update":
 112 |             # We don't track separate permissions for partial updates
 113 |             method = "update"
 114 |         elif method not in dict(PERMISSION_CHOICES):
 115 |             method = "actions"
 116 |         return method in self.endpoints.get(endpoint, [])
