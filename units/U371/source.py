 766 |     def get_context_data(self, **kwargs):
 767 |         context = super().get_context_data(**kwargs)
 768 |         if self.action in ("detail", "update"):
 769 |             context["submissions"] = (
 770 |                 self.object.submissions.all()
 771 |                 .exclude(state=SubmissionStates.DRAFT)
 772 |                 .with_sorted_speakers()
 773 |             )
 774 |         return context
