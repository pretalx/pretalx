 139 |     def _configure_submission_types(self):
 140 |         if self.event.cfp.require_duration:
 141 |             # Hide default duration, it's never used as the duration field is required
 142 |             self.fields["submission_type"].widget.description_field = None
 143 |         types, restricted_by_access_code = available_submission_types_for_submitter(
 144 |             self.event, access_code=self._resolved_access_code, instance=self.instance
 145 |         )
 146 |         if self._submission_type_locked():
 147 |             self.fields["submission_type"].queryset = types
 148 |             self.fields["submission_type"].disabled = True
 149 |             return
 150 |         self._bind_choice_field("submission_type", types, restricted_by_access_code)
 151 |         if (
 152 |             "submission_type" in self.fields
 153 |             and "duration" in self.fields
 154 |             and not self.fields["duration"].required
 155 |         ):
 156 |             self.fields["duration"].help_text += " " + str(phrases.base.duration_help)
