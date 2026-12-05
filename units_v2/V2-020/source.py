 134 |     def form_valid(self, form, skip_logging=False):
 135 |         _has_super = hasattr(super(), "form_valid")
 136 | 
 137 |         if skip_logging:
 138 |             if _has_super:
 139 |                 return super().form_valid(form)
 140 |             return self._save_form(form)
 141 | 
 142 |         old_data = None
 143 |         if (
 144 |             self.object
 145 |             and hasattr(self.object, "get_instance_data")
 146 |             and not self.object._state.adding
 147 |         ):
 148 |             old_object = self.object.__class__.objects.get(pk=self.object.pk)
 149 |             old_data = old_object.get_instance_data()
 150 | 
 151 |         result = super().form_valid(form) if _has_super else self._save_form(form)
 152 | 
 153 |         action = getattr(self, "action", getattr(self, "permission_action", None))
 154 |         if message := self.messages.get(action):
 155 |             messages.success(self.request, message)
 156 | 
 157 |         if form.has_changed() and hasattr(self.object, "log_action"):
 158 |             new_data = None
 159 |             if hasattr(self.object, "get_instance_data"):
 160 |                 new_data = self.object.get_instance_data()
 161 | 
 162 |             log_kwargs = self.get_log_kwargs()
 163 |             if old_data is not None and new_data is not None:
 164 |                 log_kwargs["old_data"] = old_data
 165 |                 log_kwargs["new_data"] = new_data
 166 | 
 167 |             self.object.log_action(self.get_log_action(), **log_kwargs)
 168 |         return result
