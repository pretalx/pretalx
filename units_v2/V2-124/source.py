 191 |     def compute_guid(self) -> str | None:
 192 |         prefix = None
 193 |         code = None
 194 |         if self.user_id:
 195 |             prefix = "user"
 196 |             code = self.user.code
 197 |         if not code:
 198 |             prefix = "speaker"
 199 |             code = self.code
 200 |         if not code:
 201 |             # code is always set except for unsaved objects
 202 |             return None
 203 |         return str(
 204 |             uuid.uuid5(GlobalSettings().get_instance_identifier(), f"{prefix}:{code}")
 205 |         )
