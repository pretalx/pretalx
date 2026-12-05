 269 | @transaction.atomic
 270 | def correct_unverified_email(user, address, *, event=None, orga=False):
 271 |     if user.email_verification_state != EmailVerificationState.UNVERIFIED:
 272 |         raise VerificationError(
 273 |             "Only unverified accounts may correct their address directly"
 274 |         )
 275 |     address = address.lower().strip()
 276 |     try:
 277 |         validate_email_unique(address, exclude_user=user)
 278 |     except ValidationError as error:
 279 |         raise PendingEmailTakenError from error
 280 |     old_email = user.email
 281 |     user.email = address
 282 |     user.save(update_fields=["email"])
 283 |     send_verification_mail(user, KIND_VERIFY, event=event, orga=orga, free_pass=True)
 284 |     user.log_action(
 285 |         "pretalx.user.email.verification.correct",
 286 |         data={"old_email": old_email, "new_email": user.email},
 287 |     )
