 118 | def apply_signup_capacity_defaults(schedule, user=None):
 119 |     """Set the session capacity to the room capacity.
 120 | 
 121 |     Runs on non-visible sessions too, so that warnings and other integrations
 122 |     like expansion on room update work.
 123 |     """
 124 |     if not schedule.event.get_feature_flag("attendee_signup"):
 125 |         return
 126 |     scheduled_in_schedule = Q(
 127 |         slots__schedule=schedule,
 128 |         slots__room__capacity__isnull=False,
 129 |         slots__start__isnull=False,
 130 |     )
 131 |     qs = annotate_requires_signup(
 132 |         Submission.objects.filter(
 133 |             scheduled_in_schedule, attendee_signup_capacity__isnull=True
 134 |         )
 135 |         .select_related("track", "submission_type")
 136 |         .annotate(
 137 |             room_capacity=Min("slots__room__capacity", filter=scheduled_in_schedule)
 138 |         )
 139 |         .distinct()
 140 |     ).filter(_annotated_requires_signup=True)
 141 |     updates = [(submission, submission.room_capacity) for submission in qs]
 142 |     apply_signup_capacity_changes(schedule.event, updates, user=user)
