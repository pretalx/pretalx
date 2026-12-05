 391 | def signed_up_submission_codes(event, user):
 392 |     if user.is_anonymous:
 393 |         return set()
 394 |     return set(
 395 |         signed_up_submissions_for_user(event, user)
 396 |         .values_list("code", flat=True)
 397 |         .distinct()
 398 |     )
