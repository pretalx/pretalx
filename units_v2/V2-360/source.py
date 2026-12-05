  30 | def create_user(*, email, name="", password=None, **kwargs):
  31 |     """Single entry point for creating User objects.
  32 | 
  33 |     Extra kwargs are forwarded to the User constructor.
  34 |     """
  35 |     name = (name or "").strip()
  36 |     kwargs.setdefault("locale", get_language())
  37 |     kwargs.setdefault("timezone", timezone.get_current_timezone_name())
  38 | 
  39 |     user = User(email=email, name=name, **kwargs)
  40 |     if password is None:
  41 |         user.set_unusable_password()
  42 |     else:
  43 |         user.set_password(password)
  44 |     user.clean()
  45 |     user.save()
  46 |     return user
