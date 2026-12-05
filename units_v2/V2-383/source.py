 101 | def cancel_signup(submission, *, user):
 102 |     with transaction.atomic():
 103 |         locked = _lock_submission(submission)
 104 |         signup = get_confirmed_signup_for_user(locked, user)
 105 |         if not signup:
 106 |             return None
 107 |         signup.state = AttendeeSignupStates.CANCELED
 108 |         signup.save(update_fields=["state"])
 109 |         signup.log_action(".cancel", person=user)
 110 |     return signup
