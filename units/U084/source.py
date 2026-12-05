 196 |     def clean(self):
 197 |         cleaned_data = super().clean()
 198 |         unlabelled = {
 199 |             f"value_{label_id}"
 200 |             for label_id in self.new_label_ids
 201 |             if not cleaned_data.get(f"label_{label_id}")
 202 |         }
 203 |         values = {
 204 |             name: value
 205 |             for name, value in cleaned_data.items()
 206 |             if name.startswith("value_")
 207 |             and value is not None
 208 |             and name not in unlabelled
 209 |         }
 210 |         duplicates = {
 211 |             value for value, count in Counter(values.values()).items() if count > 1
 212 |         }
 213 |         if duplicates:
 214 |             error = _("A score cannot be used twice in the same review category.")
 215 |             for field_name, value in values.items():
 216 |                 if value in duplicates:
 217 |                     self.add_error(field_name, error)
 218 |             self.add_error(None, error)
 219 |         return cleaned_data
