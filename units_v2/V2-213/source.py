 163 |     def to_representation(self, instance):
 164 |         data = super().to_representation(instance)
 165 |         if self._hide_reviewer_identity:
 166 |             data.pop("user", None)
 167 |         return data
