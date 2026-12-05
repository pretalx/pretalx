 222 |     def get_unversioned_serializer_class(self):
 223 |         if self.can_change_submissions:
 224 |             return SubmissionOrgaSerializer
 225 |         if self.is_orga:
 226 |             return SubmissionReviewerSerializer
 227 |         return SubmissionSerializer
