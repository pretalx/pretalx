  21 | def cfp_deadlines(event):
  22 |     deadlines = [
  23 |         (deadline.astimezone(event.tz), submission_type)
  24 |         for deadline, types in submission_types_by_deadline(event).items()
  25 |         for submission_type in types
  26 |     ]
  27 |     if event.cfp.deadline:
  28 |         deadlines.append((event.cfp.deadline.astimezone(event.tz), None))
  29 |     return deadlines
