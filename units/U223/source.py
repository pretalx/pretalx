   8 | def validate_unique_track_name(track):
   9 |     """Reject duplicate ``Track.name`` within an event.
  10 | 
  11 |     Compares display strings rather than filtering on raw I18n JSON; see
  12 |     ``validate_unique_submission_type_name`` for the rationale.
  13 |     """
  14 |     if not (track.event_id and track.name):
  15 |         return
  16 |     name = str(track.name)
  17 |     siblings = track.event.tracks.exclude(pk=track.pk)
  18 |     if any(str(other.name) == name for other in siblings):
  19 |         raise ValidationError({"name": _("You already have a track by this name!")})
