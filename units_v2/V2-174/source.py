 265 |     def __init__(self, *args, has_arrived_permission=None, **kwargs):
 266 |         super().__init__(*args, **kwargs)
 267 |         if has_arrived_permission is None:
 268 |             has_arrived_permission = self.has_event_permission("mark_arrived")
 269 |         self.has_arrived_permission = has_arrived_permission
 270 |         self.exclude = list(self.exclude)
 271 |         if not self.has_update_permission:
 272 |             self.exclude += list(self.sensitive_columns)
