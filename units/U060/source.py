 284 |     @transaction.atomic()
 285 |     def perform_create(self, serializer):
 286 |         data = serializer.validated_data
 287 |         question = data["question"]
 288 |         submission = data.get("submission")
 289 |         speaker = data.get("speaker")
 290 |         review = data.get("review")
 291 |         target = submission or speaker or review
 292 | 
 293 |         options = data.get("options") or []
 294 |         match question.variant:
 295 |             case QuestionVariant.CHOICES:
 296 |                 value = options[0] if options else None
 297 |             case QuestionVariant.MULTIPLE:
 298 |                 value = options
 299 |             case QuestionVariant.FILE:
 300 |                 value = data.get("answer_file") or data.get("answer")
 301 |             case _:
 302 |                 value = data.get("answer")
 303 | 
 304 |         existing = question.answers.filter(
 305 |             submission=submission, speaker=speaker, review=review
 306 |         ).first()
 307 |         old_value = existing.answer_string if existing else None
 308 | 
 309 |         answer = save_answer(
 310 |             question=question, value=value, target_object=target, existing=existing
 311 |         )
 312 |         serializer.instance = answer
 313 | 
 314 |         new_value = answer.answer_string
 315 |         if existing is None or old_value != new_value:
 316 |             key = f"question-{question.pk}"
 317 |             answer.log_parent.log_action(
 318 |                 ".update",
 319 |                 person=self.request.user,
 320 |                 orga=True,
 321 |                 old_data={key: old_value} if old_value else None,
 322 |                 new_data={key: new_value},
 323 |             )
