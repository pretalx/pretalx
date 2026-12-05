 324 | def finalize_registration(user, *, event=None, orga=False, invited_email=None):
 325 |     if promote_on_invitation_match(user, invited_email):
 326 |         return
 327 |     send_verification_mail(user, KIND_VERIFY, event=event, orga=orga)
