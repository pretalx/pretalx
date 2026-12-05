   8 | def validate_speaker_on_talk(talk, speaker):
   9 |     if talk and speaker and not talk.speakers.filter(pk=speaker.pk).exists():
  10 |         raise ValidationError(
  11 |             {"speaker": _("This speaker is not a speaker of the given submission.")}
  12 |         )
