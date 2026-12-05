 355 |     def validate(self, data):
 356 |         question = self.get_with_fallback(data, "question")
 357 | 
 358 |         if question.variant in (QuestionVariant.CHOICES, QuestionVariant.MULTIPLE):
 359 |             options = self.get_with_fallback(data, "options")
 360 |             if not options:
 361 |                 raise exceptions.ValidationError(
 362 |                     {
 363 |                         "options": "This field is required for choice or multiple-choice question."
 364 |                     }
 365 |                 )
 366 |             for option in options:
 367 |                 if option.question_id != question.pk:
 368 |                     raise exceptions.ValidationError(
 369 |                         {
 370 |                             "options": f"Option {option.pk} does not belong to question {question.pk}."
 371 |                         }
 372 |                     )
 373 | 
 374 |         target = question.target
 375 |         required_input = self._INPUT_FIELDS[target]
 376 |         if not self.get_with_fallback(data, self.fields[required_input].source):
 377 |             raise exceptions.ValidationError(
 378 |                 {required_input: f"This field is required for {target} questions."}
 379 |             )
 380 |         for other_target, other_input in self._INPUT_FIELDS.items():
 381 |             if other_target == target:
 382 |                 continue
 383 |             if self.get_with_fallback(data, self.fields[other_input].source):
 384 |                 raise exceptions.ValidationError(
 385 |                     {other_input: f"Cannot set {other_input} for {target} question."}
 386 |                 )
 387 | 
 388 |         return super().validate(data)
