 399 |     def clean(self):
 400 |         data = super().clean()
 401 | 
 402 |         is_login = data.get("login_email") and data.get("login_password")
 403 |         is_register = (
 404 |             data.get("register_email")
 405 |             and data.get("register_password")
 406 |             and data.get("register_name")
 407 |         )
 408 | 
 409 |         if not (is_login or is_register):
 410 |             raise ValidationError(self.FIELDS_ERROR)
 411 | 
 412 |         if self._is_rate_limited():
 413 |             raise ValidationError(self.error_messages["rate_limit"], code="rate_limit")
 414 | 
 415 |         if is_login:
 416 |             return self._clean_login(data)
 417 | 
 418 |         self.is_registration = True
 419 |         return self._clean_register(data)
