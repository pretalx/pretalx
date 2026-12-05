 693 |     def post(self, request, *args, **kwargs):
 694 |         action = self.request.POST.get("review_submit") or "save"
 695 |         if action == "abstain":
 696 |             Review.objects.get_or_create(
 697 |                 user=self.request.user, submission=self.submission
 698 |             )
 699 |             return redirect(self.get_success_url())
 700 |         if action == "skip_for_now":
 701 |             key = f"{self.request.event.slug}_ignored_reviews"
 702 |             ignored_submissions = self.request.session.get(key) or []
 703 |             ignored_submissions.append(self.submission.pk)
 704 |             self.request.session[key] = ignored_submissions
 705 |             return redirect(self.get_success_url())
 706 |         return super().post(request, *args, **kwargs)
