 242 |     def get_instance_data(self):
 243 |         data = {}
 244 |         if not self._state.adding:
 245 |             data = {
 246 |                 "name": self.name or (self.user.name if self.user else None),
 247 |                 "email": self.email,
 248 |                 "user_email": self.user.email if self.user else None,
 249 |                 "profile_picture": (
 250 |                     self.profile_picture.avatar.name
 251 |                     if self.profile_picture_id and self.profile_picture.avatar
 252 |                     else None
 253 |                 ),
 254 |             }
 255 |         result = super().get_instance_data() | data
 256 |         result.pop("invitation_token", None)
 257 |         return result
