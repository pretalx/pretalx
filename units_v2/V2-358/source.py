  21 | def create_speaker_profile(event, *, name=None, email=None, locale=None, log_user=None):
  22 |     """Create a managed, organiser-created speaker profile.
  23 | 
  24 |     Invitation sending must be handled separately."""
  25 |     if not email and not name:
  26 |         raise ValueError("create_speaker_profile() requires an email or a name")
  27 |     profile = SpeakerProfile(
  28 |         event=event,
  29 |         name=name or None,
  30 |         email=email or None,
  31 |         locale=locale or None,
  32 |         origin=SpeakerProfileOrigin.ORGA,
  33 |     )
  34 |     profile.save()
  35 |     profile.log_action(
  36 |         "pretalx.speaker.create",
  37 |         person=log_user,
  38 |         orga=True,
  39 |         data={"email": profile.effective_email, "name": profile.get_display_name()},
  40 |     )
  41 |     return profile
