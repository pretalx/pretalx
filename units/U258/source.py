 338 |     def __init__(self, *args, **kwargs):
 339 |         super().__init__(*args, **kwargs)
 340 |         request = self.context.get("request")
 341 |         if not request or not getattr(request, "event", None):
 342 |             return
 343 |         self.fields["question"].queryset = questions_for_user(
 344 |             request.event, request.user
 345 |         )
 346 |         self.fields["submission"].queryset = request.event.submissions.all()
 347 |         self.fields["person"].queryset = submitters_for_event(
 348 |             request.event, include_bare=True
 349 |         )
 350 |         self.fields["review"].queryset = request.event.reviews.all()
 351 |         self.fields["options"].child_relation.queryset = AnswerOption.objects.filter(
 352 |             question__event=request.event
 353 |         )
