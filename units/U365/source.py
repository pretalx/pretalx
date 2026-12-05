 285 |     def value_has_arrived(self, record):
 286 |         if not record.accepted_submission_count:
 287 |             return None
 288 |         return record.has_arrived
