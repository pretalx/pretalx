 193 | def resolve_log_changes(activitylog):
 194 |     if not activitylog.data:
 195 |         return None
 196 |     raw_changes = activitylog.data.get("changes")
 197 |     if not raw_changes:
 198 |         return None
 199 |     obj = activitylog.content_object
 200 |     if not obj:
 201 |         return None
 202 |     result = {}
 203 |     for key, value in raw_changes.items():
 204 |         display = value.copy()
 205 |         if not value.get("old") and not value.get("new"):
 206 |             continue
 207 |         if key.startswith("question-"):
 208 |             question = None
 209 |             if activitylog.event:
 210 |                 question_pk = key.split("-", 1)[-1]
 211 |                 question = activitylog.event.questions.filter(pk=question_pk).first()
 212 |             if question:
 213 |                 display["question"] = question
 214 |                 display["label"] = question.question
 215 |         elif form_field := settings_form_fields().get(type(obj), {}).get(key):
 216 |             display["form_field"] = form_field
 217 |             display["label"] = form_field.label
 218 |             if key in ("locales", "content_locales"):
 219 |                 locale_names = dict(obj.available_content_locales)
 220 |                 display["choices"] = {
 221 |                     code: get_locale_name(code, locale_names) for code in locale_names
 222 |                 }
 223 |         elif "." in key:
 224 |             display["label"] = key.split(".")[-1].replace("_", " ").capitalize()
 225 |         else:
 226 |             try:
 227 |                 field = obj.__class__._meta.get_field(key)
 228 |                 display["field"] = field
 229 |                 if isinstance(field, (ManyToOneRel, ManyToManyRel)):
 230 |                     display["label"] = field.related_model._meta.verbose_name_plural
 231 |                 else:
 232 |                     display["label"] = field.verbose_name
 233 |                 match field:
 234 |                     case ForeignKey():
 235 |                         display["old_display"] = resolve_foreign_key(
 236 |                             field, value.get("old")
 237 |                         )
 238 |                         display["new_display"] = resolve_foreign_key(
 239 |                             field, value.get("new")
 240 |                         )
 241 |                     case ManyToManyField():
 242 |                         display["old_display"] = resolve_many_to_many(
 243 |                             field, value.get("old")
 244 |                         )
 245 |                         display["new_display"] = resolve_many_to_many(
 246 |                             field, value.get("new")
 247 |                         )
 248 |             except FieldDoesNotExist:
 249 |                 display["label"] = EXTRA_CHANGE_LABELS.get(key) or key.capitalize()
 250 |         result[key] = display
 251 |     return result
