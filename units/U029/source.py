 581 |     @transaction.atomic
 582 |     def form_valid(self, form):
 583 |         if self.formset and not self.formset.is_valid():
 584 |             return self.get(self.request, *self.args, **self.kwargs)
 585 | 
 586 |         old_submission_data = {}
 587 |         old_questions_data = {}
 588 |         old_submission = Submission.all_objects.get(pk=form.instance.pk)
 589 |         old_submission_data = old_submission.get_instance_data() or {}
 590 |         old_questions_data = self.qform.serialize_answers() or {}
 591 | 
 592 |         form.save()
 593 |         self.qform.save()
 594 |         self.save_formset(form.instance)
 595 | 
 596 |         if (
 597 |             form.instance.state != SubmissionStates.DRAFT
 598 |             and not form.instance._state.adding
 599 |             and (
 600 |                 form.has_changed()
 601 |                 or self.qform.has_changed()
 602 |                 or (self.formset and self.formset.has_changed())
 603 |             )
 604 |         ):
 605 |             apply_field_changes(form.instance, form.changed_data)
 606 |             new_submission_data = form.instance.get_instance_data() or {}
 607 |             new_questions_data = self.qform.serialize_answers() or {}
 608 |             form.instance.log_action(
 609 |                 "pretalx.submission.update",
 610 |                 person=self.request.user,
 611 |                 old_data=json_roundtrip(old_submission_data | old_questions_data),
 612 |                 new_data=json_roundtrip(new_submission_data | new_questions_data),
 613 |             )
 614 |         elif (
 615 |             form.instance.state == SubmissionStates.DRAFT
 616 |             and self.request.POST.get("action", "submit") == "dedraft"
 617 |         ):
 618 |             if self.submission_limit_message:
 619 |                 messages.success(self.request, phrases.base.saved)
 620 |                 messages.error(self.request, self.submission_limit_message)
 621 |                 return redirect(self.object.urls.user_base)
 622 |             url = reverse(
 623 |                 "cfp:event.cfp.restart",
 624 |                 kwargs={"event": self.request.event.slug, "code": form.instance.code},
 625 |             )
 626 |             if form.instance.access_code:
 627 |                 url += f"?access_code={form.instance.access_code.code}"
 628 |             return redirect(url)
 629 |         messages.success(self.request, phrases.base.saved)
 630 |         return redirect(self.object.urls.user_base)
