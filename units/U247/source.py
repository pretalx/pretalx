 711 |     @classmethod
 712 |     def get_can_see_all_reviews(cls, event, user):
 713 |         if not event or not user or not user.pk:
 714 |             return False
 715 |         return user.has_perm("submission.list_all_review", event)
