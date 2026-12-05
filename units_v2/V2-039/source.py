 250 |     def __init__(self, *args, merged, survivor, **kwargs):
 251 |         self.merged = merged
 252 |         self.survivor = survivor
 253 |         self.event = merged.event
 254 |         super().__init__(*args, **kwargs)
 255 |         self.items = []
 256 |         locale_names = dict(self.event.named_locales)
 257 |         for field in MERGE_PROFILE_FIELDS:
 258 |             merged_value = getattr(merged, field) or ""
 259 |             survivor_value = getattr(survivor, field) or ""
 260 |             if field == "locale":
 261 |                 merged_value = locale_names.get(merged_value, merged_value)
 262 |                 survivor_value = locale_names.get(survivor_value, survivor_value)
 263 |             self._add_item(
 264 |                 field,
 265 |                 label=cfp_field_label(
 266 |                     self.event,
 267 |                     field,
 268 |                     default=SpeakerProfile._meta.get_field(field).verbose_name,
 269 |                 ),
 270 |                 kind="markdown" if field == "biography" else "text",
 271 |                 merged_value=merged_value,
 272 |                 survivor_value=survivor_value,
 273 |             )
 274 |         if merged.profile_picture_id or survivor.profile_picture_id:
 275 |             self._add_item(
 276 |                 "picture",
 277 |                 label=_("Profile picture"),
 278 |                 kind="picture",
 279 |                 merged_value=merged.profile_picture,
 280 |                 survivor_value=survivor.profile_picture,
 281 |             )
 282 |         merged_availabilities = list(merged.availabilities.all())
 283 |         survivor_availabilities = list(survivor.availabilities.all())
 284 |         if merged_availabilities or survivor_availabilities:
 285 |             self._add_item(
 286 |                 "availability",
 287 |                 label=_("Availability"),
 288 |                 kind="availability",
 289 |                 merged_value=merged_availabilities,
 290 |                 survivor_value=survivor_availabilities,
 291 |             )
 292 |         questions = active_questions(self.event, target=QuestionTarget.SPEAKER)
 293 |         merged_answers = {
 294 |             answer.question_id: answer
 295 |             for answer in merged.answers.filter(question__in=questions).select_related(
 296 |                 "question"
 297 |             )
 298 |         }
 299 |         survivor_answers = {
 300 |             answer.question_id: answer
 301 |             for answer in survivor.answers.filter(
 302 |                 question__in=questions
 303 |             ).select_related("question")
 304 |         }
 305 |         for question in questions:
 306 |             merged_answer = merged_answers.get(question.pk)
 307 |             survivor_answer = survivor_answers.get(question.pk)
 308 |             if not merged_answer and not survivor_answer:
 309 |                 continue
 310 |             self._add_item(
 311 |                 f"question_{question.pk}",
 312 |                 label=question.question,
 313 |                 kind="text",
 314 |                 merged_value=merged_answer.answer_string if merged_answer else "",
 315 |                 survivor_value=survivor_answer.answer_string if survivor_answer else "",
 316 |             )
