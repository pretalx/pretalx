 132 |     def update(self, instance, validated_data):
 133 |         track = validated_data.pop("track", None)
 134 |         submission_type = validated_data.pop("submission_type", None)
 135 |         instance = super().update(instance, validated_data)
 136 |         if track is not None:
 137 |             instance.tracks.set([track])
 138 |         elif "track" in self.initial_data:
 139 |             instance.tracks.clear()
 140 |         if submission_type is not None:
 141 |             instance.submission_types.set([submission_type])
 142 |         elif "submission_type" in self.initial_data:
 143 |             instance.submission_types.clear()
 144 |         return instance
