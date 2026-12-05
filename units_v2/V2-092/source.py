  24 | def merged_speaker_availabilities(schedule):
  25 |     """Returns a ``{slot_pk: [Availability, ...]}`` dict.
  26 | 
  27 |     One pass for the full schedule rather than per-session access
  28 |     to cut down on queries.
  29 |     """
  30 |     event = schedule.event
  31 |     speaker_avails = collections.defaultdict(list)
  32 |     for avail in event.valid_availabilities.filter(person__isnull=False):
  33 |         speaker_avails[avail.person_id].append(avail)
  34 | 
  35 |     result = {}
  36 |     talks = (
  37 |         schedule.talks.filter(submission__isnull=False)
  38 |         .select_related("submission")
  39 |         .with_sorted_speakers()
  40 |     )
  41 |     for talk in talks:
  42 |         speaker_sets = [
  43 |             speaker_avails[speaker.pk]
  44 |             for speaker in talk.submission.sorted_speakers
  45 |             if speaker_avails[speaker.pk]
  46 |         ]
  47 |         if len(speaker_sets) == 1:
  48 |             result[talk.id] = Availability.union(speaker_sets[0])
  49 |         elif speaker_sets:
  50 |             result[talk.id] = Availability.intersection(*speaker_sets)
  51 |         else:
  52 |             result[talk.id] = []
  53 |     return result
