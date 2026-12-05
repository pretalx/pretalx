 155 | def filter_by_accepted_role(qs, role):
 156 |     """Filter speakers/users on the ``accepted_submission_count`` annotation.
 157 |     The caller must have annotated ``accepted_submission_count`` first (see
 158 |     ``annotate_speaker_submission_counts`` / ``annotate_user_submission_counts``).
 159 |     """
 160 |     if role == "speaker":
 161 |         return qs.filter(accepted_submission_count__gt=0)
 162 |     if role == "submitter":
 163 |         return qs.filter(accepted_submission_count=0)
 164 |     return qs
