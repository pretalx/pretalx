 377 |     def _clean_register(self, data):
 378 |         if data.get("register_password") != data.get("register_password_repeat"):
 379 |             self.add_error(
 380 |                 "register_password_repeat",
 381 |                 ValidationError(phrases.base.passwords_differ),
 382 |             )
 383 |         try:
 384 |             validate_email_unique(data.get("register_email"))
 385 |         except ValidationError:
 386 |             # We rate limit this response, as it is a user-enumeration gate.
 387 |             self._increment_rate_limit()
 388 |             self.add_error(
 389 |                 "register_email",
 390 |                 ValidationError(
 391 |                     _(
 392 |                         "We already have a user with that email address. Did you already register "
 393 |                         "before and just need to log in?"
 394 |                     )
 395 |                 ),
 396 |             )
 397 |         return data
