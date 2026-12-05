  36 |     def __init__(
  37 |         self,
  38 |         *args,
  39 |         event=None,
  40 |         review_mapping=None,
  41 |         submissions=None,
  42 |         reviewers=None,
  43 |         **kwargs,
  44 |     ):
  45 |         self.event = event
  46 |         self.review_mapping = review_mapping or {}
  47 |         self.reviewers = (
  48 |             reviewers
  49 |             if reviewers is not None
  50 |             else self.event.reviewers.order_by("name")
  51 |         ).prefetch_related("assigned_reviews", "teams", "teams__limit_tracks")
  52 |         self.submissions = (
  53 |             (
  54 |                 submissions
  55 |                 if submissions is not None
  56 |                 else self.event.submissions.order_by("title")
  57 |             )
  58 |             .select_related("track")
  59 |             .prefetch_related("assigned_reviewers")
  60 |         )
  61 |         self.reviewers_by_track = defaultdict(set)
  62 |         for team in event_reviewer_teams(self.event).prefetch_related(
  63 |             "members", "limit_tracks"
  64 |         ):
  65 |             if team.limit_tracks.exists():
  66 |                 for track in team.limit_tracks.all():
  67 |                     self.reviewers_by_track[track].update(team.members.all())
  68 |             else:
  69 |                 self.reviewers_by_track[None].update(team.members.all())
  70 |         super().__init__(*args, **kwargs)
