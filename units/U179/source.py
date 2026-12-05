 115 |     def __init__(self, *args, **kwargs):
 116 |         super().__init__(*args, **kwargs)
 117 |         if self.event:
 118 |             for field in ("avatar", "availabilities"):
 119 |                 if field not in self.fields:
 120 |                     continue
 121 |                 if not getattr(self.event.cfp, f"request_{field}"):
 122 |                     self.fields.pop(field, None)
 123 |                 elif getattr(self.event.cfp, f"require_{field}"):
 124 |                     self.fields[field].required = True
