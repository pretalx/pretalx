  47 |     def __init__(self, event, options=None):
  48 |         self.event = event
  49 |         self.options = {**self.default_options(event), **(options or {})}
