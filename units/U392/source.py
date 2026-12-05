   9 | def propagate_default_duration(submission_type):
  10 |     for submission in submission_type.submissions.select_related(
  11 |         "event", "submission_type"
  12 |     ).filter(duration__isnull=True):
  13 |         update_duration(submission)
