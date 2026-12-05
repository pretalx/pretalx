 123 | @transaction.atomic
 124 | def shred_speaker_profile(profile, *, user=None):
 125 |     """Delete a submission-less speaker profile."""
 126 |     if not profile.is_managed:
 127 |         raise ValueError("Only managed speaker profiles can be deleted this way.")
 128 |     if profile.submissions.exists():
 129 |         raise ValueError("Speaker profiles with submissions cannot be deleted.")
 130 | 
 131 |     data = {
 132 |         "code": profile.code,
 133 |         "name": profile.get_display_name(),
 134 |         "email": profile.effective_email,
 135 |     }
 136 |     event = profile.event
 137 |     profile.mails.all().delete()
 138 |     for answer in profile.answers.select_related("question", "speaker__event"):
 139 |         answer.delete()  # iterate to delete answer files too
 140 |     profile.feedback.all().delete()
 141 |     profile.logged_actions().delete()
 142 |     if picture := profile.profile_picture:
 143 |         # Bump the timestamp so the regular file cleanup picks it up.
 144 |         picture.save(update_fields=["updated"])
 145 |     profile.delete()
 146 |     event.log_action("pretalx.speaker.delete", person=user, orga=True, data=data)
