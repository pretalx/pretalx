 104 | @transaction.atomic
 105 | def shred_user(user):
 106 |     """Delete ``user`` outright. Refuses if the user still has
 107 |     submissions, answers or team memberships — call ``deactivate_user``
 108 |     in that case."""
 109 |     with scopes_disabled():
 110 |         if (
 111 |             Submission.all_objects.filter(speakers__user=user).exists()
 112 |             or user.teams.exists()
 113 |             # We use two separate queries here for performance reasons:
 114 |             # Q(…) | Q(…) would run an expensive index-less join first
 115 |             # before cutting it with a LIMIT 1
 116 |             or Answer.objects.filter(speaker__user=user).exists()
 117 |             or Answer.objects.filter(submission__speakers__user=user).exists()
 118 |         ):
 119 |             raise UserDeletionError(
 120 |                 f"Cannot delete user <{user.email}> because they have submissions, answers, or teams. Please deactivate this user instead."
 121 |             )
 122 |         user.logged_actions().delete()
 123 |         actions_by(user).update(person=None)
 124 |         user.delete_files()
 125 |         for answer in Answer.objects.filter(review__user=user).select_related(
 126 |             "question", "review"
 127 |         ):
 128 |             answer.delete(skip_log=True)  # one by one so we delete answer files too
 129 |         Feedback.objects.filter(speaker__user=user).delete()
 130 |         delete_user_signal.send(None, user=user, db_delete=True)
 131 |         user.delete()
