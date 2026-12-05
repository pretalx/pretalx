 323 |     def get_visible_submissions(self, record):
 324 |         if not hasattr(record, "visible_submissions"):
 325 |             prefetch_related_objects(
 326 |                 [row.record for row in self.paginated_rows],
 327 |                 Prefetch(
 328 |                     "submissions",
 329 |                     queryset=submissions_for_user(self.event, self.user).order_by(
 330 |                         "title"
 331 |                     ),
 332 |                     to_attr="visible_submissions",
 333 |                 ),
 334 |             )
 335 |         return record.visible_submissions
