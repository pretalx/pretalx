 674 |     @transaction.atomic()
 675 |     def form_valid(self, form):
 676 |         created = form.instance._state.adding
 677 |         speaker_form = self.new_speaker_form
 678 |         if speaker_form and not speaker_form.is_valid():
 679 |             return self.form_invalid(form)
 680 |         if not self._questions_form.is_valid():
 681 |             messages.error(self.request, phrases.base.error_saving_changes)
 682 |             return self.get(self.request, *self.args, **self.kwargs)
 683 |         if not created and self._formset and not self._formset.is_valid():
 684 |             messages.error(self.request, phrases.base.error_saving_changes)
 685 |             return self.get(self.request, *self.args, **self.kwargs)
 686 |         self.object = form.instance
 687 | 
 688 |         old_submission_data = {}
 689 |         old_questions_data = {}
 690 |         if not created:
 691 |             old_submission = Submission.objects.get(pk=form.instance.pk)
 692 |             old_submission_data = old_submission.get_instance_data() or {}
 693 |             old_questions_data = self._questions_form.serialize_answers() or {}
 694 | 
 695 |         form.instance.event = self.request.event
 696 | 
 697 |         if created:
 698 |             try:
 699 |                 create_submission(
 700 |                     submission=form.instance,
 701 |                     user=self.request.user,
 702 |                     orga=True,
 703 |                     tags=form.cleaned_data.get("tags"),
 704 |                 )
 705 |             except SubmissionError as e:
 706 |                 messages.error(self.request, str(e))
 707 |                 self.object = None
 708 |                 return self.form_invalid(form)
 709 |             self.object = form.instance
 710 |             result = redirect(self.get_success_url())
 711 |         else:
 712 |             result = super().form_valid(form, skip_logging=True)
 713 |             self.object = form.instance
 714 |         if (scheduling := form.scheduling_kwargs()) is not None:
 715 |             set_wip_slot(self.object, **scheduling)
 716 |         self._questions_form.save(submission=form.instance)
 717 | 
 718 |         if created:
 719 |             if speaker_form and speaker_form.has_speaker_data:
 720 |                 try:
 721 |                     speaker_form.add_speaker_to(form.instance, user=self.request.user)
 722 |                 except SendMailException as exception:
 723 |                     messages.error(self.request, str(exception))
 724 |         elif self._formset:
 725 |             save_related_formset(
 726 |                 self._formset, parent=form.instance, fk_field="submission"
 727 |             )
 728 | 
 729 |         if message := self.messages.get(self.permission_action):
 730 |             messages.success(self.request, message)
 731 | 
 732 |         if not created and (
 733 |             form.has_changed()
 734 |             or self._questions_form.has_changed()
 735 |             or (self._formset and self._formset.has_changed())
 736 |         ):
 737 |             new_submission_data = form.instance.get_instance_data() or {}
 738 |             new_questions_data = self._questions_form.serialize_answers() or {}
 739 |             form.instance.log_action(
 740 |                 ".update",
 741 |                 person=self.request.user,
 742 |                 orga=True,
 743 |                 old_data=json_roundtrip(old_submission_data | old_questions_data),
 744 |                 new_data=json_roundtrip(new_submission_data | new_questions_data),
 745 |             )
 746 |         return result
