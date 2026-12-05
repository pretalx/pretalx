 109 |     def get_queryset(self):
 110 |         if not self.event or self.request.user.is_anonymous:
 111 |             # This happens only during API doc generation
 112 |             return Review.objects.none()
 113 | 
 114 |         queryset = (
 115 |             Review.objects.filter(
 116 |                 submission__event=self.request.event,
 117 |                 submission__in=self.visible_submissions,
 118 |             )
 119 |             .select_related("submission", "submission__event", "user")
 120 |             .with_scores()
 121 |             .prefetch_related(
 122 |                 Prefetch(
 123 |                     "answers",
 124 |                     queryset=Answer.objects.select_related(
 125 |                         "submission", "speaker"
 126 |                     ).prefetch_related("options"),
 127 |                 )
 128 |             )
 129 |             .order_by("pk")
 130 |         )
 131 |         expand = self.request.query_params.get("expand", "")
 132 |         if any(field.strip().startswith("submission") for field in expand.split(",")):
 133 |             queryset = queryset.select_related(
 134 |                 "submission__submission_type", "submission__track"
 135 |             ).prefetch_related("submission__resources")
 136 |         if self.check_expanded_fields("scores.category"):
 137 |             queryset = queryset.prefetch_related("scores__category__limit_tracks")
 138 |         if self.check_expanded_fields("submission.speakers"):
 139 |             queryset = queryset.prefetch_related(
 140 |                 Prefetch(
 141 |                     "submission__speakers__submissions",
 142 |                     queryset=self.visible_submissions,
 143 |                 )
 144 |             )
 145 |         if fields := self.check_expanded_fields(
 146 |             "submission.track", "submission.submission_type", "user"
 147 |         ):
 148 |             queryset = queryset.select_related(
 149 |                 *[field.replace(".", "__") for field in fields]
 150 |             )
 151 |         if fields := self.check_expanded_fields(
 152 |             "submission.tags", "submission.assigned_reviewers", "submission.speakers"
 153 |         ):
 154 |             expanded_paths = {"submission.speakers": "submission__speakers__user"}
 155 |             queryset = queryset.prefetch_related(
 156 |                 *[
 157 |                     expanded_paths.get(field, field.replace(".", "__"))
 158 |                     for field in fields
 159 |                 ]
 160 |             )
 161 |         return queryset
