  97 |     def to_representation(self, instance):
  98 |         """We cannot use flex fields here because our data structure changed,
  99 |         so we handle expansion manually for the duration of our v1 support.
 100 |         """
 101 |         data = super().to_representation(instance)
 102 |         request = self.context.get("request")
 103 |         track = instance.tracks.order_by("position", "pk").first()
 104 |         submission_type = instance.submission_types.order_by(
 105 |             "default_duration", "pk"
 106 |         ).first()
 107 | 
 108 |         if track and request and is_expanded(request, "track"):
 109 |             data["track"] = self._track_serializer.to_representation(track)
 110 |         else:
 111 |             data["track"] = track.pk if track else None
 112 | 
 113 |         if submission_type and request and is_expanded(request, "submission_type"):
 114 |             data["submission_type"] = (
 115 |                 self._submission_type_serializer.to_representation(submission_type)
 116 |             )
 117 |         else:
 118 |             data["submission_type"] = submission_type.pk if submission_type else None
 119 | 
 120 |         return data
