  81 | def submitters_for_event(event, include_bare=False):
  82 |     """Speakers who have any non-draft submission to ``event``.
  83 | 
  84 |     With include_bare, session-less speakers of non-CfP origin are
  85 |     included. CfP-origin speakers without any sessions are excluded
  86 |     as they are likely noise or have only drafts.
  87 |     """
  88 |     submitter_filter = Q(submissions__in=event.submissions.all())
  89 |     if include_bare:
  90 |         submitter_filter |= Q(
  91 |             submissions__isnull=True,
  92 |             origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT),
  93 |         )
  94 |     return (
  95 |         SpeakerProfile.objects.filter(submitter_filter, event=event)
  96 |         .select_related("event", "user", "profile_picture")
  97 |         .order_by("id")
  98 |         .distinct()
  99 |     )
