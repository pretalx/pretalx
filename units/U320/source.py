 117 |     def get_serializer_context(self):
 118 |         context = super().get_serializer_context()
 119 |         if not self.event:
 120 |             return context
 121 |         context["questions"] = questions_for_user(self.event, self.request.user)
 122 |         # We don’t need to check for anonymisation here, because endpoint access implies
 123 |         # that the user isn’t restricted to anonymised content.
 124 |         context["submissions"] = self.submissions_for_user
 125 |         is_public = not self.request.user.has_perm(
 126 |             "submission.orga_list_submission", self.event
 127 |         )
 128 |         context["public_tags"] = is_public
 129 |         context["public_resources"] = is_public
 130 |         return context
