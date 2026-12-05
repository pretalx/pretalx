  51 |     def update(self, instance, validated_data):
  52 |         availabilities_data = validated_data.pop("availabilities", None)
  53 |         room = super().update(instance, validated_data)
  54 |         if availabilities_data is not None:
  55 |             replace_from_serializer_data(
  56 |                 event=self.event, instance=room, availabilities_data=availabilities_data
  57 |             )
  58 |         return room
