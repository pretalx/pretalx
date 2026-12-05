 170 |     def get_endpoint_permissions_display(self):
 171 |         result = []
 172 |         for endpoint in ENDPOINTS:
 173 |             permissions = self.endpoints.get(endpoint, [])
 174 |             if permissions:
 175 |                 permission_labels = [
 176 |                     str(label)
 177 |                     for key, label in PERMISSION_CHOICES
 178 |                     if key in permissions
 179 |                 ]
 180 |                 result.append((f"/{endpoint}", permission_labels))
 181 |         return result
