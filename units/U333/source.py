 497 |     def apply_custom_ordering(self, queryset, is_descending):
 498 |         """Apply annotation for ordering and return (queryset, order_keys)."""
 499 |         answer_field = f"{QuestionTarget(self.question.target).answer_field}_id"
 500 |         answer_subquery = Answer.objects.filter(
 501 |             **{answer_field: OuterRef("pk")}, question_id=self.question.id
 502 |         ).values("answer")[:1]
 503 | 
 504 |         annotation_name = f"_question_{self.question.id}_answer"
 505 |         queryset = queryset.annotate(**{annotation_name: Subquery(answer_subquery)})
 506 |         order_field = f"{'-' if is_descending else ''}{annotation_name}"
 507 |         return queryset, [order_field]
