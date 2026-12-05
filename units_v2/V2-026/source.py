 408 |     @transaction.atomic
 409 |     def post(self, request, *args, **kwargs):
 410 |         if not self.tag_form.is_valid():
 411 |             messages.error(request, phrases.base.error_saving_changes)
 412 |             return self.get(request, *args, **kwargs)
 413 | 
 414 |         tags = self.tag_form.cleaned_data["tags"]
 415 |         action = self.tag_form.cleaned_data["action"]
 416 |         submission_codes = [
 417 |             key.removeprefix("s-")
 418 |             for key, value in request.POST.items()
 419 |             if key.startswith("s-") and value == "on"
 420 |         ]
 421 | 
 422 |         if not submission_codes:
 423 |             messages.warning(request, _("No proposals were selected."))
 424 |             return self.get(request, *args, **kwargs)
 425 | 
 426 |         submissions = self.submissions.filter(code__in=submission_codes)
 427 |         count = 0
 428 |         for submission in submissions:
 429 |             if action == "add":
 430 |                 submission.tags.add(*tags)
 431 |             else:
 432 |                 submission.tags.remove(*tags)
 433 |             count += 1
 434 | 
 435 |         if count:
 436 |             if action == "add":
 437 |                 messages.success(
 438 |                     request, _("Added tags to {count} proposals.").format(count=count)
 439 |                 )
 440 |             else:
 441 |                 messages.success(
 442 |                     request,
 443 |                     _("Removed tags from {count} proposals.").format(count=count),
 444 |                 )
 445 | 
 446 |         # Redirect to next_url if available, otherwise stay on page
 447 |         next_url = get_next_url(request)
 448 |         if next_url:
 449 |             return redirect(next_url)
 450 |         return self.get(request, *args, **kwargs)
