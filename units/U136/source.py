  77 |     def _load_all_answers(self):
  78 |         try:
  79 |             record_ids = [row.record.pk for row in self.rows]
  80 |         except (
  81 |             AttributeError,
  82 |             TypeError,
  83 |         ):  # pragma: no cover -- defensive fallback for partially-initialised tables
  84 |             record_ids = [record.pk for record in self.data]
  85 | 
  86 |         if not record_ids:
  87 |             self._answers_cache = {}
  88 |             return
  89 | 
  90 |         questions = [
  91 |             column.column.question
  92 |             for column in self.columns
  93 |             if isinstance(column.column, QuestionColumn)
  94 |         ]
  95 |         filter_field = self._get_answer_filter_field()
  96 |         answers = (
  97 |             Answer.objects.filter(**{filter_field: record_ids}, question__in=questions)
  98 |             .select_related("question")
  99 |             .prefetch_related("options")
 100 |         )
 101 |         self._answers_cache = {}
 102 |         cache_key = f"{self._question_model}_id"
 103 |         for answer in answers:
 104 |             answer_key = getattr(answer, cache_key, None)
 105 |             self._answers_cache.setdefault(answer_key, {})[answer.question_id] = answer
