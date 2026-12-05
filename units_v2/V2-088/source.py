 708 |     def get_success_url(self) -> str:
 709 |         action = self.request.POST.get("review_submit")
 710 |         if action == "save":
 711 |             return self.submission.orga_urls.reviews
 712 |             # save, skip_for_now, save_and_next
 713 | 
 714 |         key = f"{self.request.event.slug}_ignored_reviews"
 715 |         ignored_submissions = self.request.session.get(key) or []
 716 |         unreviewed = unreviewed_submissions_for_user(
 717 |             self.request.event, self.request.user
 718 |         )
 719 |         next_submission = unreviewed.exclude(pk__in=ignored_submissions).first()
 720 |         if not next_submission:
 721 |             # Nothing left under the current ignore list. Reset it (keep only
 722 |             # the just-skipped submission so we don't bounce straight back to
 723 |             # it) and retry — but only if the reset actually changes the
 724 |             # exclusion set, otherwise the second query would be identical.
 725 |             new_ignored = [self.submission.pk] if action == "skip_for_now" else []
 726 |             if set(new_ignored) != set(ignored_submissions):
 727 |                 next_submission = unreviewed.exclude(pk__in=new_ignored).first()
 728 |             ignored_submissions = new_ignored
 729 |         self.request.session[key] = ignored_submissions
 730 |         if next_submission:
 731 |             return next_submission.orga_urls.reviews
 732 |         messages.success(self.request, _("You have no proposals left to review!"))
 733 |         return self.request.event.orga_urls.reviews
