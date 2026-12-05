 157 |     def get_form(self, from_storage=False):
 158 |         stored_files = self.get_files()
 159 |         if self.request.method == "GET" or from_storage:
 160 |             data = self.get_form_data()
 161 |             form = self.form_class(
 162 |                 data=data or None,
 163 |                 initial=self.get_form_initial() if not data else {},
 164 |                 files=stored_files if data else None,
 165 |                 **self.get_form_kwargs(),
 166 |             )
 167 |         else:
 168 |             # Merge stored session files so previously uploaded files
 169 |             # survive back-navigation without requiring re-upload.
 170 |             files = self.request.FILES.copy()
 171 |             for key, value in (stored_files or {}).items():
 172 |                 if key not in files and not self._is_cleared(key):
 173 |                     files[key] = value
 174 |             form = self.form_class(
 175 |                 data=self.request.POST, files=files, **self.get_form_kwargs()
 176 |             )
 177 |         self._annotate_stored_filenames(form, stored_files)
 178 |         return form
