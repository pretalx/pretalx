 241 |     def get_files(self):
 242 |         saved_files = self.cfp_session["files"].get(self.identifier, {})
 243 |         files = {}
 244 |         dropped = []
 245 |         for field, field_dict in saved_files.items():
 246 |             file_data = field_dict.copy()
 247 |             tmp_name = file_data.pop("tmp_name")
 248 |             try:
 249 |                 files[field] = UploadedFile(
 250 |                     file=self.file_storage.open(tmp_name), **file_data
 251 |                 )
 252 |             except FileNotFoundError:
 253 |                 # The CfP temp upload has been cleaned up (e.g. by the OS
 254 |                 # temp-reaper between sessions); drop the broken entry so
 255 |                 # the user can re-upload instead of seeing a 500.
 256 |                 dropped.append(field)
 257 |         if dropped:
 258 |             remaining = {k: v for k, v in saved_files.items() if k not in dropped}
 259 |             self.cfp_session["files"][self.identifier] = remaining
 260 |         return files or None
