  83 |     def value_submission_types(self, record):
  84 |         return [
  85 |             submission_type.name for submission_type in record.submission_types.all()
  86 |         ]
