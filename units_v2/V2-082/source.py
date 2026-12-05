  34 |     @cached_property
  35 |     def grouped_placeholders(self):
  36 |         placeholders = self.get_valid_placeholders(ignore_data=True)
  37 |         grouped = defaultdict(list)
  38 |         specificity = ["slot", "submission", "user", "event", "other"]
  39 |         for placeholder in placeholders.values():
  40 |             if not placeholder.is_visible:
  41 |                 continue
  42 |             placeholder.rendered_sample = escape(placeholder.render_sample(self.event))
  43 |             for arg in specificity:
  44 |                 if arg in placeholder.required_context:
  45 |                     grouped[arg].append(placeholder)
  46 |                     break
  47 |             else:
  48 |                 grouped["other"].append(placeholder)
  49 |         return grouped
