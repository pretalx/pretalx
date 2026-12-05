 178 | def talks_for_event(event):
 179 |     """Submissions that have a slot in ``event``'s current released schedule.
 180 | 
 181 |     Returns an empty queryset before the first schedule release.
 182 |     """
 183 |     if event.current_schedule:
 184 |         return talks_for_schedule(event.current_schedule).with_sorted_speakers()
 185 |     return event.submissions.none()
