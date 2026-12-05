 594 |     def form_valid(self, form):
 595 |         submissions = form.get_submissions()
 596 |         people = form.get_speakers(submissions=submissions)
 597 |         questions = form.cleaned_data["questions"] or form.get_question_queryset()
 598 |         data = {"url": self.request.event.urls.user_submissions}
 599 |         for person in people:
 600 |             missing = missing_questions_for_speaker(
 601 |                 speaker=person, submissions=submissions, questions=questions
 602 |             )
 603 |             if missing:
 604 |                 # Question text is organiser-authored, so the assembled
 605 |                 # markdown bullet list is trusted content.
 606 |                 data["questions"] = mark_safe(  # noqa: S308
 607 |                     "\n".join(f"- {question.question}" for question in missing)
 608 |                 )
 609 |                 mail = render_template_to_mail(
 610 |                     mail_template_by_role(
 611 |                         self.request.event, MailTemplateRoles.QUESTION_REMINDER
 612 |                     ),
 613 |                     locale=person.effective_locale,
 614 |                     safe_extra_context=data,
 615 |                     context_kwargs={"user": Recipient(person)},
 616 |                 )
 617 |                 save_draft(mail, to_speakers=[person])
 618 |         return super().form_valid(form)
