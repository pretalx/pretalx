  20 | def get_talk_warnings(
  21 |     schedule,
  22 |     talk,
  23 |     with_speakers=True,
  24 |     room_avails=None,
  25 |     room_overlap_ids=None,
  26 |     speaker_overlaps_by_talk=None,
  27 | ) -> list:
  28 |     """A list of warnings that apply to this slot.
  29 | 
  30 |     Warnings are dictionaries with a ``type`` (``room`` or
  31 |     ``speaker``, for now) and a ``message`` fit for public display.
  32 |     This only considers availability based warnings.
  33 | 
  34 |     ``room_overlap_ids`` and ``speaker_overlaps_by_talk`` short-circuit
  35 |     the per-talk overlap queries when warnings are fetched in bulk.
  36 |     """
  37 |     if not talk.start or not talk.submission or not talk.room:
  38 |         return []
  39 |     warnings = []
  40 |     warnings.extend(_signup_capacity_warnings(talk))
  41 |     availability = talk.as_availability
  42 |     url = talk.submission.orga_urls.base
  43 |     if schedule.use_room_availabilities:
  44 |         if room_avails is None:
  45 |             room_avails = talk.room.full_availability
  46 |         if room_avails and not any(
  47 |             room_availability.contains(availability)
  48 |             for room_availability in room_avails
  49 |         ):
  50 |             warnings.append(
  51 |                 {
  52 |                     "type": "room",
  53 |                     "message": str(
  54 |                         _("Room {room_name} is not available at the scheduled time.")
  55 |                     ).format(
  56 |                         room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}"
  57 |                     ),
  58 |                     "url": url,
  59 |                 }
  60 |             )
  61 |     if room_overlap_ids is not None:
  62 |         overlaps = talk.pk in room_overlap_ids
  63 |     else:
  64 |         overlaps = (
  65 |             TalkSlot.objects.filter(
  66 |                 schedule=schedule,
  67 |                 room=talk.room,
  68 |                 start__lt=talk.real_end,
  69 |                 end__gt=talk.start,
  70 |             )
  71 |             .exclude(pk=talk.pk)
  72 |             .exists()
  73 |         )
  74 |     if overlaps:
  75 |         warnings.append(
  76 |             {
  77 |                 "type": "room_overlap",
  78 |                 "message": _(
  79 |                     "Another session in the same room overlaps with this one."
  80 |                 ),
  81 |                 "url": url,
  82 |             }
  83 |         )
  84 | 
  85 |     for speaker in talk.submission.sorted_speakers:
  86 |         if with_speakers:
  87 |             speaker_avails = speaker.full_availability
  88 |             if speaker_avails and not any(
  89 |                 speaker_availability.contains(availability)
  90 |                 for speaker_availability in speaker_avails
  91 |             ):
  92 |                 warnings.append(
  93 |                     {
  94 |                         "type": "speaker",
  95 |                         "speaker": {
  96 |                             "name": speaker.get_display_name(),
  97 |                             "code": speaker.code,
  98 |                         },
  99 |                         "message": str(
 100 |                             _("{speaker} is not available at the scheduled time.")
 101 |                         ).format(speaker=speaker.get_display_name()),
 102 |                         "url": url,
 103 |                     }
 104 |                 )
 105 |         if speaker_overlaps_by_talk is not None:
 106 |             overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.pk, ())
 107 |         else:
 108 |             overlaps = (
 109 |                 TalkSlot.objects.filter(
 110 |                     schedule=schedule,
 111 |                     submission__speakers=speaker,
 112 |                     start__lt=talk.real_end,
 113 |                     end__gt=talk.start,
 114 |                 )
 115 |                 .exclude(pk=talk.pk)
 116 |                 .exists()
 117 |             )
 118 |         if overlaps:
 119 |             warnings.append(
 120 |                 {
 121 |                     "type": "speaker",
 122 |                     "speaker": {
 123 |                         "name": speaker.get_display_name(),
 124 |                         "code": speaker.code,
 125 |                     },
 126 |                     "message": str(
 127 |                         _(
 128 |                             "{speaker} is scheduled for another session at the same time."
 129 |                         )
 130 |                     ).format(speaker=speaker.get_display_name()),
 131 |                     "url": url,
 132 |                 }
 133 |             )
 134 | 
 135 |     return warnings
