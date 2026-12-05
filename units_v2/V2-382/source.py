  24 | def delete_review(review, *, person=None):
  25 |     with transaction.atomic():
  26 |         # Delete one by one so files get cleaned up.
  27 |         for answer in review.answers.all():
  28 |             answer.delete(skip_log=True)
  29 |         review.delete(log_kwargs={"person": person, "orga": True})
