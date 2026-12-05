  66 |     @extend_schema_field(list[int])
  67 |     def get_answers(self, obj):
  68 |         questions = self.context.get("questions", [])
  69 |         if not questions:
  70 |             return []
  71 |         question_pks = {q.pk for q in questions if q.target == QuestionTarget.SPEAKER}
  72 |         # Use prefetched answers, filter in Python
  73 |         answers = sorted(
  74 |             [a for a in obj.answers.all() if a.question_id in question_pks],
  75 |             key=lambda a: a.question.position,
  76 |         )
  77 |         if serializer := self.get_extra_flex_field("answers"):
  78 |             return serializer.to_representation(answers)
  79 |         return [a.pk for a in answers]
