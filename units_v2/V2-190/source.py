   8 | def validate_email_unique(email, *, exclude_user=None):
   9 |     """Raise ``ValidationError`` when ``email`` collides with another
  10 |     user's address (case-insensitive).
  11 | 
  12 |     ``exclude_user`` is for the editing case: an unchanged email would
  13 |     otherwise collide with the caller's own row.
  14 |     """
  15 |     from pretalx.person.models import User  # noqa: PLC0415 -- predicate
  16 | 
  17 |     qs = User.objects.all()
  18 |     if exclude_user is not None:
  19 |         qs = qs.exclude(pk=exclude_user.pk)
  20 |     if qs.filter(email__iexact=email).exists():
  21 |         raise ValidationError(
  22 |             {
  23 |                 "email": _("There already exists an account for this email address.")
  24 |                 + " "
  25 |                 + _("Please choose a different email address.")
  26 |             }
  27 |         )
