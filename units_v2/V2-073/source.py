 244 | def get_image_for_model(*, model: str, pk: int, field: str):
 245 |     model_class = {
 246 |         "Answer": Answer,
 247 |         "Event": Event,
 248 |         "Profilepicture": ProfilePicture,
 249 |         "Submission": Submission,
 250 |     }.get(model)
 251 |     if model_class is None:
 252 |         return None
 253 |     with scopes_disabled():
 254 |         queryset = model_class.objects.filter(pk=pk)
 255 |         if model == "Submission":
 256 |             queryset = queryset.select_related("event")
 257 |         elif model == "Answer":
 258 |             queryset = queryset.select_related(
 259 |                 "question__event", "submission", "speaker", "review"
 260 |             )
 261 |         instance = queryset.first()
 262 |     if not instance:
 263 |         return None
 264 |     return getattr(instance, field, None) or None
