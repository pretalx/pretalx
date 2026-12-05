 149 |     def update_field_config(self, step_id, field_key, label=None, help_text=None):
 150 |         config = self.config.copy()
 151 |         self._ensure_step_config(config, step_id)
 152 |         fields = config["steps"][step_id]["fields"]
 153 |         field_config = next((f for f in fields if f.get("key") == field_key), None)
 154 | 
 155 |         if field_config:
 156 |             if label:
 157 |                 field_config["label"] = label
 158 |             if help_text:
 159 |                 field_config["help_text"] = help_text
 160 |         else:
 161 |             new_config = {"key": field_key}
 162 |             if label:
 163 |                 new_config["label"] = label
 164 |             if help_text:
 165 |                 new_config["help_text"] = help_text
 166 |             fields.append(new_config)
 167 | 
 168 |         self.save_config(config)
