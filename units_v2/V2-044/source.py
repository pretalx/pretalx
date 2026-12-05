  67 |     def get_config(self, data, json_compat=False):
  68 |         if isinstance(data, str) and data:
  69 |             data = json.loads(data)
  70 |         if not isinstance(data, dict):
  71 |             return {}
  72 | 
  73 |         config = {"steps": {}}
  74 |         steps = data.get("steps", {})
  75 |         if isinstance(steps, dict):
  76 |             for key, value in steps.items():
  77 |                 config["steps"][key] = self._get_step_config_from_data(value)
  78 |         if json_compat:
  79 |             config = json_roundtrip(config)
  80 |         return config
