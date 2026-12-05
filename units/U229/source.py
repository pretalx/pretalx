  58 |     def _apply_json_subfields(self):
  59 |         touched_paths = set()
  60 |         for field, path in self.Meta.json_fields.items():
  61 |             if field not in self.cleaned_data:
  62 |                 continue
  63 |             data_dict = getattr(self.instance, path, None) or {}
  64 |             data_dict[field] = self.cleaned_data.get(field)
  65 |             setattr(self.instance, path, data_dict)
  66 |             touched_paths.add(path)
  67 |         return touched_paths
