 625 |     @cached_property
 626 |     def score_categories(self):
 627 |         track = self.track
 628 |         track_filter = models.Q(limit_tracks__isnull=True)
 629 |         if track:
 630 |             track_filter |= models.Q(limit_tracks__in=[track])
 631 |         return self.event.score_categories.filter(track_filter, active=True).order_by(
 632 |             "id"
 633 |         )
