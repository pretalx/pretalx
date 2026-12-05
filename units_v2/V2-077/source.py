 133 |     def __init__(
 134 |         self,
 135 |         *args,
 136 |         event=None,
 137 |         user=None,
 138 |         has_update_permission=None,
 139 |         has_delete_permission=None,
 140 |         filterset=None,
 141 |         for_export=False,
 142 |         **kwargs,
 143 |     ):
 144 |         self.event = event
 145 |         self.user = user
 146 |         self.filterset = filterset
 147 |         self.for_export = for_export
 148 |         self._ordering_applied = False
 149 |         if has_update_permission is None:
 150 |             has_update_permission = self.has_event_permission(self.update_permission)
 151 |         if has_delete_permission is None:
 152 |             has_delete_permission = self.has_event_permission(self.delete_permission)
 153 |         self.has_update_permission = has_update_permission
 154 |         self.has_delete_permission = has_delete_permission
 155 |         if self.default_columns is None:
 156 |             raise ImproperlyConfigured(
 157 |                 f"{type(self).__name__} must declare default_columns."
 158 |             )
 159 |         super().__init__(*args, **kwargs)
 160 |         if not self._order_by:
 161 |             self._reflect_data_ordering()
