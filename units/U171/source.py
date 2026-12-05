 341 |     @transaction.atomic
 342 |     def post(self, request, *args, **kwargs):
 343 |         submission_code = request.POST.get("_submission", "")
 344 |         submission = self.submissions.filter(code=submission_code).first()
 345 |         if not submission:
 346 |             if is_htmx(request):
 347 |                 return HttpResponse(status=404)
 348 |             messages.error(request, phrases.base.error_saving_changes)
 349 |             return redirect(request.path)
 350 | 
 351 |         instance = (
 352 |             request.event.reviews.filter(user=request.user, submission=submission)
 353 |             .prefetch_related("scores", "scores__category")
 354 |             .first()
 355 |         )
 356 |         form = self._build_form(submission, instance=instance, bind_data=True)
 357 | 
 358 |         if form.is_valid():
 359 |             if form.has_changed():
 360 |                 form.save()
 361 |             if not is_htmx(request):
 362 |                 messages.success(request, phrases.base.saved)
 363 |                 return redirect(request.path)
 364 |             row = self._build_row(submission, form, state="saved")
 365 |         else:
 366 |             if not is_htmx(request):
 367 |                 messages.error(request, phrases.base.error_saving_changes)
 368 |                 return redirect(request.path)
 369 |             row = self._build_row(submission, form, state="error")
 370 | 
 371 |         return render(
 372 |             request,
 373 |             "orga/review/bulk.html#bulk-review-row",
 374 |             {"row": row, "can_view_speakers": self.can_view_speakers},
 375 |         )
