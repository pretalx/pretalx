 892 |     def get_form(self):
 893 |         if self.form_type == "submission":
 894 |             form_class = ReviewerForProposalForm
 895 |         else:
 896 |             form_class = ProposalForReviewerForm
 897 |         kwargs = {}
 898 |         if is_htmx(self.request):
 899 |             field_code = self.request.POST.get("_field", "")
 900 |             if self.form_type == "submission":
 901 |                 kwargs["submissions"] = self.request.event.submissions.filter(
 902 |                     code=field_code
 903 |                 )
 904 |             else:
 905 |                 kwargs["reviewers"] = self.request.event.reviewers.filter(
 906 |                     code=field_code
 907 |                 )
 908 |         return form_class(
 909 |             self.request.POST if self.request.method == "POST" else None,
 910 |             files=self.request.FILES if self.request.method == "POST" else None,
 911 |             event=self.request.event,
 912 |             prefix=self.form_type,
 913 |             review_mapping=self.review_mapping,
 914 |             **kwargs,
 915 |         )
