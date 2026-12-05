 281 |     def __init__(
 282 |         self,
 283 |         *args,
 284 |         request=None,
 285 |         hide_login=False,
 286 |         hide_register=False,
 287 |         no_buttons=False,
 288 |         password_reset_link=None,
 289 |         success_url=None,
 290 |         orga=False,
 291 |         **kwargs,
 292 |     ):
 293 |         kwargs.pop("event", None)
 294 |         self.request = request
 295 |         self.is_registration = False
 296 |         self.hide_login = hide_login
 297 |         self.hide_register = hide_register
 298 |         self.no_buttons = no_buttons
 299 |         self.password_reset_link = password_reset_link
 300 |         self.success_url = success_url
 301 |         super().__init__(*args, **kwargs)
 302 |         if not orga:
 303 |             del self.fields["keep_logged_in"]
