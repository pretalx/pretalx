 274 |     def validate(self, data):
 275 |         data = super().validate(data)
 276 |         question = self.get_with_fallback(data, "question")
 277 |         if "options" in data and question.variant == QuestionVariant.MULTIPLE:
 278 |             try:
 279 |                 validate_option_count(
 280 |                     data["options"], question.min_options, question.max_options
 281 |                 )
 282 |             except DjangoValidationError as exc:
 283 |                 raise exceptions.ValidationError({"options": exc.messages}) from exc
 284 |         if data.get("answer_file") and question.variant == QuestionVariant.FILE:
 285 |             extensions = [
 286 |                 ext
 287 |                 for exts in resolve_file_types(question.allowed_file_types).values()
 288 |                 for ext in exts
 289 |             ]
 290 |             if Path(data["answer_file"].name).suffix.lower() not in extensions:
 291 |                 raise exceptions.ValidationError(
 292 |                     {
 293 |                         "answer_file": "This file type is not allowed for this "
 294 |                         f"question, it has to be one of: {', '.join(extensions)}"
 295 |                     }
 296 |                 )
 297 |         return data
