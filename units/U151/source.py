  42 |     def __init__(self, *args, **kwargs):
  43 |         obj = kwargs.pop("obj", None)
  44 |         super().__init__(*args, **kwargs)
  45 |         if not getattr(self, "instance", None):
  46 |             if obj:
  47 |                 self.instance = obj
  48 |             elif getattr(self, "obj", None):
  49 |                 self.instance = self.obj
  50 |         for field, path in self.Meta.json_fields.items():
  51 |             data_dict = getattr(self.instance, path) or {}
  52 |             if field in data_dict:
  53 |                 self.fields[field].initial = data_dict.get(field)
  54 |             else:
  55 |                 defaults = self.instance._meta.get_field(path).default()
  56 |                 self.fields[field].initial = defaults.get(field)
