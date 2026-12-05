 304 | def set_verification_state(user, state, *, actor):
 305 |     if state not in (
 306 |         EmailVerificationState.VERIFIED,
 307 |         EmailVerificationState.UNVERIFIED,
 308 |     ):
 309 |         raise ValueError(
 310 |             "Administrators may only set accounts to verified or unverified"
 311 |         )
 312 |     if user.email_verification_state == state:
 313 |         return
 314 |     user.email_verification_state = state
 315 |     user.save(update_fields=["email_verification_state"])
 316 |     user.log_action(
 317 |         "pretalx.user.email.verification.set",
 318 |         person=actor,
 319 |         orga=True,
 320 |         data={"state": state},
 321 |     )
