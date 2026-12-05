  44 | @rules.predicate
  45 | def is_deletable_speaker_profile(user, obj):
  46 |     from pretalx.person.models import SpeakerProfile  # noqa: PLC0415 -- predicate
  47 | 
  48 |     if not isinstance(obj, SpeakerProfile):
  49 |         return False
  50 |     if not obj.is_managed:
  51 |         return False
  52 |     submission_count = getattr(obj, "submission_count", None)
  53 |     if submission_count is not None:
  54 |         return submission_count == 0
  55 |     return not obj.submissions.exists()
