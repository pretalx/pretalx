  45 |     def __init__(self, *args, can_delete_profile=False, **kwargs):
  46 |         super().__init__(*args, **kwargs)
  47 |         if not can_delete_profile:
  48 |             self.fields.pop("delete_profile")
