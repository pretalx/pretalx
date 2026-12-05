 221 |     def save(self, *args, **kwargs):
 222 |         instance = super().save(*args, **kwargs)
 223 |         for score in self.label_fields:
 224 |             score_id = score["score"].id
 225 |             if any(f"_{score_id}" in changed for changed in self.changed_data):
 226 |                 value = self.cleaned_data.get(f"value_{score_id}")
 227 |                 label = self.cleaned_data.get(f"label_{score_id}")
 228 |                 if value is None or value == "":
 229 |                     score["score"].delete()
 230 |                 else:
 231 |                     score["score"].value = value
 232 |                     score["score"].label = label
 233 |                     score["score"].save()
 234 |         for score in self.new_label_ids:
 235 |             value = self.cleaned_data.get(f"value_{score}")
 236 |             label = self.cleaned_data.get(f"label_{score}")
 237 |             if (value is not None) and label:
 238 |                 ReviewScore.objects.create(category=instance, value=value, label=label)
 239 |         return instance
