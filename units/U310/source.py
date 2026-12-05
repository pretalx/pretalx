  11 | def validate_speakers_within_limit(event, *, current, pending, additional):
  12 |     """Raise if adding more speakers would exceed the per-proposal limit.
  13 | 
  14 |     ``current`` is the number of speakers already on the proposal (count
  15 |     1 for an unsaved proposal where the submitter is the first speaker),
  16 |     ``pending`` the number of unaccepted invitations, and ``additional``
  17 |     the number of new speakers about to be added or invited.
  18 | 
  19 |     Deliberately not wired into ``Submission.clean()``: the limit gates
  20 |     the *act of adding* a speaker, not the proposal's persistent state.
  21 |     Once speakers are on a proposal, blocking unrelated edits because
  22 |     ``current > max_speakers`` (e.g. an organiser lowered the limit, or
  23 |     a reviewer is updating a different field) would be hostile, and a
  24 |     validation error cannot force a speaker removal.
  25 |     """
  26 |     max_speakers = event.cfp.max_speakers
  27 |     if max_speakers is None:
  28 |         max_speakers = DEFAULT_MAX_SPEAKERS
  29 |     if current + pending + additional > max_speakers:
  30 |         raise ValidationError(
  31 |             _(
  32 |                 "This would exceed the maximum of {max} speakers per proposal. "
  33 |                 "Currently: {current} speaker(s) and {pending} pending invitation(s)."
  34 |             ).format(max=max_speakers, current=current, pending=pending)
  35 |         )
