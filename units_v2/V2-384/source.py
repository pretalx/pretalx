 181 |     def get_label_fields(self):
 182 |         for score in self.label_fields:
 183 |             score_id = score["score"].id
 184 |             yield (self[f"value_{score_id}"], self[f"label_{score_id}"])
