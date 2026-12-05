 211 | def question_answer_summary(*, question, talks, speakers):
 212 |     """Counts and grouped answers for ``question`` over a filtered scope."""
 213 |     answers = (
 214 |         question.answers.filter(Q(speaker__in=speakers) | Q(submission__in=talks))
 215 |         .order_by("pk")
 216 |         .distinct()
 217 |     )
 218 |     match question.variant:
 219 |         case QuestionVariant.CHOICES | QuestionVariant.MULTIPLE:
 220 |             grouped_answers = (
 221 |                 answers.order_by("options")
 222 |                 .values("options", "options__answer")
 223 |                 .annotate(count=Count("id"))
 224 |                 .order_by("-count")
 225 |             )
 226 |         case QuestionVariant.FILE:
 227 |             grouped_answers = [{"answer": answer, "count": 1} for answer in answers]
 228 |         case _:
 229 |             grouped_answers = (
 230 |                 answers.order_by("answer")
 231 |                 .values("answer")
 232 |                 .annotate(count=Count("id"))
 233 |                 .order_by("-count")
 234 |             )
 235 |     return {
 236 |         "answer_count": answers.count(),
 237 |         "missing_answers": count_missing_answers(
 238 |             question, filter_speakers=speakers, filter_talks=talks
 239 |         ),
 240 |         "grouped_answers": grouped_answers,
 241 |     }
