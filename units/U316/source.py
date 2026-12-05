 184 |     def get_queryset(self):
 185 |         questions = questions_for_user(self.event, self.request.user)
 186 |         queryset = AnswerOption.objects.filter(
 187 |             question__in=questions,
 188 |             question__variant__in=[QuestionVariant.CHOICES, QuestionVariant.MULTIPLE],
 189 |         ).select_related("question", "question__event", "question__event__cfp")
 190 |         for field in self.check_expanded_fields(
 191 |             "question.tracks", "question.submission_types"
 192 |         ):
 193 |             queryset = queryset.prefetch_related(field.replace(".", "__"))
 194 |         return queryset
