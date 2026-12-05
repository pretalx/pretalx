  34 |     @classmethod
  35 |     def get_questions(cls, event, user):
  36 |         if not event or not user or not user.pk:
  37 |             return []
  38 |         return questions_for_user(event, user).filter(target=cls.question_target)
